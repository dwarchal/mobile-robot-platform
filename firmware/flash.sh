#!/usr/bin/env bash
# Usage: ./flash.sh <SketchDir>   — compile and upload in the romi-fw container
set -euo pipefail
SKETCH=${1:?sketch dir}
echo "== host: $(. /etc/os-release; echo $PRETTY_NAME), groups: $(id -nG)"
podman image exists romi-fw || podman build -t romi-fw .
FQBN=$(podman run --rm romi-fw arduino-cli board listall pololu | grep -oE 'pololu-a-star:avr:a-star32[Uu]4\S*' | head -1)
echo "== FQBN: ${FQBN:?not found}"
PORT=$(ls /dev/ttyACM* 2>/dev/null | head -1 || true)
echo "== PORT: ${PORT:?no /dev/ttyACM* — is the board plugged in?}"
podman run --rm -it -v "$PWD":/work -v /dev:/dev \
  --group-add keep-groups --security-opt label=disable \
  romi-fw sh -c "arduino-cli compile --fqbn $FQBN $SKETCH && arduino-cli upload -p $PORT --fqbn $FQBN $SKETCH"
echo "== DONE"
