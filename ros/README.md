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
