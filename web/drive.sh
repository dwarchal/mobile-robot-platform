#!/bin/sh
# Run on the Pi: ./drive.sh to start motor bridge + web page, ./drive.sh stop to stop.
set -e
cd "$(dirname "$0")"

if [ "$1" = stop ]; then
  podman stop --ignore teleop bridge
  exit
fi

# Without lingering, systemd kills the containers when the SSH session that started them ends.
loginctl enable-linger
podman stop --ignore teleop bridge >/dev/null
common="--rm -d --replace --net=host --ipc=host --security-opt label=disable"
# The executable is started directly so that "podman stop" can zero the motors.
podman run $common --name bridge --device /dev/i2c-1 --group-add keep-groups \
  localhost/romi-ros /ws/install/romi_bridge/lib/romi_bridge/romi_bridge
podman run $common --name teleop -v "$PWD:/web:ro" localhost/romi-ros python3 /web/server.py
echo "Open on the phone: http://$(hostname -I | cut -d' ' -f1):8000"
