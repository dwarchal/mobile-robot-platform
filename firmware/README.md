# Firmware (Romi 32U4)

Arduino sketches for the Pololu Romi 32U4 Control Board. Nothing is installed on the host:
`arduino-cli` runs in a Podman container (`romi-fw`, built from `Containerfile`).

| Sketch | Purpose |
|---|---|
| `Blink/` | Smoke test: toolchain, upload, board alive |
| `RomiRPiSlave/` | Pololu's `RomiRPiSlaveDemo` (library `PololuRPiSlave`, unmodified): the board is an I²C slave at address 20 (0x14); the Pi sets motors/LEDs and reads encoders, battery, buttons, IMU data |
| `AutoTest/` | Cycles left / right / both forward / both back (2 s each, power 100/300); prints encoder counts and battery voltage over serial |

## Usage

```
./flash.sh AutoTest   # compile + upload (board must be plugged in via USB)
./monitor.sh          # serial monitor, 115200 baud, Ctrl+C to exit
```

Notes:
- Motors need battery power: press the power button (slide switch stays Off). USB alone only powers the logic.
- The serial port disappears and returns during upload (bootloader); `flash.sh` handles it.
- **Power warning:** with the Pi on the header, USB from a computer also powers the Pi and the lidar through the board's 5 V rail (observed 2026-11-30). A laptop port cannot supply that, so flash with the Pi removed from the header (or shut the Pi down and verify first).
- Requires Podman (rootless) and membership in the `dialout` group.
