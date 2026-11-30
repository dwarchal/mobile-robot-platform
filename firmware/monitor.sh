#!/usr/bin/env bash
# Usage: ./monitor.sh   — serial monitor (Ctrl+C to exit)
PORT=$(ls /dev/ttyACM* | head -1)
podman run --rm -it -v /dev:/dev --group-add keep-groups --security-opt label=disable \
  romi-fw arduino-cli monitor -p "$PORT" --config baudrate=115200
