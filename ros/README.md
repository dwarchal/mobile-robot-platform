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

## `romi_bridge` (M1, off-the-shelf stage — not yet run on hardware)

Python node: `/cmd_vel` → motor power over I²C, encoders → `/odom`, with a 0.5 s command watchdog.
Protocol and kinematics are plain Python modules with unit tests (no ROS, no hardware):

```
python3 src/romi_bridge/test/test_bridge.py          # 9 tests; also runs inside the image
```

Planned first run on the robot (needs the `RomiRPiSlave` firmware, Pi on the header):

```
i2cdetect -y 1                      # expect 0x14 (20)
podman run -d --rm --name bridge --net=host --device /dev/i2c-1 --group-add keep-groups \
  --security-opt label=disable localhost/romi-ros ros2 run romi_bridge romi_bridge
podman run -it --rm --net=host localhost/romi-ros ros2 run teleop_twist_keyboard teleop_twist_keyboard
```

Known unknowns, to be settled on the robot: `motor_units_per_mps` (first estimate from the unloaded
AutoTest run), the real track width, counts per revolution (nominal 1440), wheel diameter.
This node is replaced step by step by C++ (see the root README, "M4 — replacement order").
