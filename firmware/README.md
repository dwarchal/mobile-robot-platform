# Firmware (Romi 32U4)

Arduino sketches for the Pololu Romi 32U4 Control Board. Nothing is installed on the host:
`arduino-cli` runs in a Podman container (`romi-fw`, built from `Containerfile`).

| Sketch | Purpose |
|---|---|
| `Blink/` | Smoke test: toolchain, upload, board alive |
| `AutoTest/` | Cycles left / right / both forward / both back (2 s each, power 100/300); prints encoder counts and battery voltage over serial |

## Usage

```
./flash.sh AutoTest   # compile + upload (board must be plugged in via USB)
./monitor.sh          # serial monitor, 115200 baud, Ctrl+C to exit
```

Notes:
- Motors need battery power: press the power button (slide switch stays Off). USB alone only powers the logic.
- The serial port disappears and returns during upload (bootloader); `flash.sh` handles it.
- Requires Podman (rootless) and membership in the `dialout` group.
