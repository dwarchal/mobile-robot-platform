# Camera preview

Browser preview of the USB camera (UVC, MJPEG) with [µStreamer](https://github.com/pikvm/ustreamer),
installed on the Pi's host system. Not a ROS 2 image topic yet.

The camera works **only while someone is watching**: the camera module gets hot while capturing.
systemd listens on port 8080, starts the streamer on the first connection and stops it 30 s after
the last viewer leaves.

Install (on the Pi, from this directory):

```sh
sudo apt-get update && sudo apt-get install -y --no-install-recommends ustreamer curl
sudo cp camera-preview.socket camera-preview.service camera-stream.service /etc/systemd/system/
sudo systemctl daemon-reload && sudo systemctl enable --now camera-preview.socket
```

View: `http://<pi-hostname-or-ip>:8080/stream`

There is **no password**: anyone on the same network can watch. Use on a trusted network only.
While someone is watching, the streamer holds the camera. To switch the preview off:
`sudo systemctl disable --now camera-preview.socket && sudo systemctl stop camera-preview camera-stream`.
