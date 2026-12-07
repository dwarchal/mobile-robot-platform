# Camera preview

Quick browser preview of the USB camera (UVC, MJPEG) with [µStreamer](https://github.com/pikvm/ustreamer),
installed on the Pi's host system. It starts by itself when the camera is plugged in (or present at boot)
and stops when it is unplugged. Not a ROS 2 image topic yet.

Install (on the Pi, from this directory):

```sh
sudo apt-get update && sudo apt-get install -y --no-install-recommends ustreamer
sudo cp 'camera-preview@.service' /etc/systemd/system/
sudo cp 99-camera-preview.rules /etc/udev/rules.d/
sudo systemctl daemon-reload && sudo udevadm control --reload
sudo udevadm trigger --subsystem-match=video4linux --action=add
```

View: `http://<pi-hostname-or-ip>:8080/stream`

There is **no password**: anyone on the same network can watch. Use on a trusted network only.
While the preview runs it holds the camera; stop it (`sudo systemctl stop 'camera-preview@video0'`)
before another program opens the device.
