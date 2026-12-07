# ROS 2 on the Raspberry Pi (container)

ROS 2 Jazzy runs in a Podman container on the Pi (Ubuntu 24.04 host, nothing ROS-related installed on the host).
`sllidar_ros2` is not available as an apt package for Jazzy, so the image builds it from source.

```
podman build -t romi-ros .
podman run -d --rm --name lidar --net=host --device /dev/ttyUSB0 \
  --group-add keep-groups --security-opt label=disable \
  localhost/romi-ros ros2 launch sllidar_ros2 sllidar_c1_launch.py serial_port:=/dev/ttyUSB0
```

Verified (2026-11-30): RPLIDAR C1 health OK, `/scan` at 10.0 Hz (Standard mode, 5 kHz sample rate, 16 m max range).

## `romi_bridge` (M1, off-the-shelf stage)

Python node: `/cmd_vel` → motor power over I²C, encoders → `/odom`, with a 0.5 s command watchdog.
Protocol and kinematics are plain Python modules with unit tests (no ROS, no hardware):

```
python3 src/romi_bridge/test/test_bridge.py          # 9 tests; also runs inside the image
```

Planned first run on the robot (needs the `RomiRPiSlave` firmware, Pi on the header):

```
i2cdetect -y 1                      # expect 0x14 (20)
podman run -d --rm --name bridge --net=host --ipc=host --device /dev/i2c-1 --group-add keep-groups \
  --security-opt label=disable localhost/romi-ros /ws/install/romi_bridge/lib/romi_bridge/romi_bridge
podman run -it --rm --net=host --ipc=host localhost/romi-ros ros2 run teleop_twist_keyboard teleop_twist_keyboard
```

Start the node's executable directly, not through `ros2 run`: otherwise `podman stop` ends in SIGKILL
and the node cannot send zero to the motors (the Pololu firmware has no watchdog).

`motor_units_per_mps` is still the estimate from the unloaded AutoTest run (open loop, so the real speed
differs under load). Track width (141 mm) and wheel diameter (70 mm) agree with the floor runs below.
Counts per revolution: nominal 1440 kept (hand check 2026-12-07, 10 turns: left 1437.6, right 1435.4).
This node is replaced step by step by C++ (see the root README, "M4 — replacement order").

### First hardware run (2026-11-30, wheels in the air)

- I²C at the default 100 kHz works, but the Pi's controller returns occasional `EIO`/`ETIMEDOUT`
  (known clock-stretching weakness): 2/300 polls at 50 Hz read-only, 10/2479 cycles (0.4 %) during a run
  with the lidar and motors running. The node counts the errors and skips the cycle instead of crashing.
  Open: does a lower bus speed or a different poll rate remove them? (measure before/after)
- `/cmd_vel` 0.1 m/s for 2 s → odometry x = 0.168 m (nominal 0.2 m, wheels unloaded, not calibrated).
- Bridge + lidar + motors together: `get_throttled=0x0`, ~50 °C, `/scan` 10.0 Hz, battery ~7.45 V at rest.

### I²C read: repeated start vs two transactions (2026-12-07, one run each)

While driving from the phone the wheels sometimes jumped with an unchanged command. The node read the
status with a repeated start; Pololu's Pi code avoids that and pauses 100 µs after every write.
Robot standing, zero motor power, 3000 cycles at 50 Hz per method:

| method | I²C errors | reads with wrong data, no error | time per cycle |
|---|---|---|---|
| write + read with repeated start (before) | 12 | 11 | 5.8 ms |
| two transactions, 100 µs pause (now) | 5 | 0 | 6.2 ms |
| Pololu's byte-by-byte read | 1 | 0 | 14.6 ms |

Errors still happen. That the wrong data caused the jumps is likely, not proven: confirm by driving.

### Floor run, straight line (2026-12-07, one run)

`/cmd_vel` 0.15 m/s for 9.5 s (plus up to 0.5 s watchdog), open loop:

| | forward | sideways |
|---|---|---|
| `/odom` | 1.399 m | 0.174 m left (heading +9.6 deg) |
| tape measure | 1.40 m | 0.17 m left |

Odometry matches the tape. The drift comes from unequal wheel speeds without feedback control;
it is the "before" measurement for the wheel-speed PID (M4).

Spin in place (one run, left): stopped at 1099 deg by `/odom` (3 turns + 19 deg); the final heading
on the floor matched by eye, so the 141 mm track width is kept.

Containers that talk to each other need `--net=host --ipc=host`: without a shared IPC namespace,
DDS discovery works (nodes see each other) but the shared-memory data path does not, so messages
silently never arrive (teleop in one container, bridge in another: wheels did not turn).
