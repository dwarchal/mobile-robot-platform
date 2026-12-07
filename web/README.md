# Phone teleop

Drive the robot from a phone browser: joystick, STOP, speed limit and an optional camera view
(needs [`../camera`](../camera)). `server.py` publishes `/cmd_vel`; `romi_bridge` does the rest.

A second page, `/status`, shows battery voltage, whether the robot moves, speed, distance, Pi temperature
and uptime, and the I²C error count.

On the Pi, with the `romi-ros` image built (see [`../ros`](../ros)), from this directory:

```sh
./drive.sh        # then open http://<pi-hostname-or-ip>:8000 on the phone
./drive.sh stop
```

`drive.sh` enables lingering for your user (`loginctl enable-linger`), so that the containers keep
running after you log out of SSH. The page is up some 15 s after the start.

## Start at boot

Once, on the Pi, with these files in `~/web`:

```sh
mkdir -p ~/.config/systemd/user && cp ~/web/romi-drive.service ~/.config/systemd/user/
loginctl enable-linger
systemctl --user daemon-reload && systemctl --user enable --now romi-drive
```

Stop it before running anything else that publishes `/cmd_vel` or uses the I²C bus:
`systemctl --user stop romi-drive`. Switch autostart off with `systemctl --user disable romi-drive`.

## Open it as `http://robot.local`

Once, on the Pi, from this directory: announce the name over mDNS and forward port 80.

```sh
sudo apt-get update && sudo apt-get install -y --no-install-recommends avahi-daemon
sudo sed -i 's/^#\?host-name=.*/host-name=robot/' /etc/avahi/avahi-daemon.conf
sudo systemctl restart avahi-daemon
sudo cp web-port80.socket web-port80.service /etc/systemd/system/
sudo systemctl daemon-reload && sudo systemctl enable --now web-port80.socket
```

The robot stops when commands stop arriving (`romi_bridge` watchdog, 0.5 s). The Pololu firmware
has no watchdog of its own: if the bridge process dies while driving, use the power button.

There is **no password**: anyone on the same network can drive. Use on a trusted network only.

Tests (no ROS, no hardware): `python3 -B test_server.py` and `python3 -B test_telemetry.py`
