# Bill of materials

Prices as listed by the shop on 2026-11-10, per unit, without shipping.
TME prices are net (excl. VAT); Swiss shop prices include Swiss VAT.

## Bought

| # | Part | Manufacturer / part no. | Shop | Link | Qty | Unit price |
|---|---|---|---|---|---|---|
| 1 | Romi Chassis Kit – Red (chassis, 2× 120:1 HP motors, 70×8 mm wheels, ball caster, battery contacts) | Pololu 3502 | TME | [link](https://www.tme.eu/ch/en/details/pololu-3502/frames-and-chassis/pololu/romi-chassis-kit-red/) | 1 | € 6.83 (clearance) |
| 2 | Romi Encoder Pair Kit, 12 CPR, 3.5–18 V | Pololu 3542 | TME | [link](https://www.tme.eu/ch/en/details/pololu-3542/accessories-for-micromotors/pololu/romi-encoder-pair-kit-12-cpr-3-5-18v/) | 1 pair | € 13.97 |
| 3 | 5 V, 3.2 A Step-Down Voltage Regulator D36V28F5 (reserve, see [D2](decisions.md#d2-power)) | Pololu 3782 | TME | [link](https://www.tme.eu/ch/en/details/pololu-3782/converter-modules/pololu/5v-3-2a-step-down-voltage-reg-d36v28f5/) | 1 | € 21.80 |
| 4 | Romi 32U4 Control Board | Pololu 3544 | BerryBase CH | [link](https://www.berrybase.ch/pololu-romi-32u4-control-board) | 1 | CHF 68.10 |
| 5 | RPLIDAR C1 laser ranging sensor (incl. CP2102 USB adapter and cable) | Slamtec C1 | Maker-Shop | [link](https://www.maker-shop.ch/rplidar-c1-laser-ranging-sensor) | 1 | CHF 79.90 |
| 6 | eneloop AA 2000 mAh NiMH, 8-pack | Panasonic | digitec | [link](https://www.digitec.ch/en/s1/product/panasonic-eneloop-8-pcs-aa-2000-mah-batteries-5828759) | 2 | CHF 79 for 6 + 7 together |
| 7 | eneloop 8-slot charger | Panasonic BQ-CC63 | digitec | [link](https://www.digitec.ch/en/s1/product/panasonic-eneloop-8-zellen-charger-bq-cc63-1-pcs-chargers-without-battery-battery-charger-8770383) | 1 | (see 6) |
| 8 | C920s Pro USB webcam, UVC, 1080p30, 78° FOV, autofocus, 1/4"-20 tripod thread in the clip — optional extension (live video), bought 2026-12 (replaced the Waveshare OV5640 camera, returned) | Logitech C920s | Galaxus | [link](https://www.galaxus.ch/en/s1/product/logitech-c920s-pro-2-mpx-webcams-10714329) | 1 | CHF 48.50 |

## Already owned

| Part | Notes |
|---|---|
| Raspberry Pi 4 Model B, 8 GB | main computer |
| microSD card | OS |
| Micro-USB cable | flashing the 32U4 board |
| M2 standoff set (Nainine) | top plate to the chassis (2.3 mm chassis holes) |
| M2.5 standoff set (same thread as the 4× M2.5 11 mm standoffs shipped with the Romi 32U4) | Pi on the control board; lidar to the top plate |
| Soldering iron, wires, multimeter | assembly |

## Still to get

| Part | Notes |
|---|---|
| Top plate ~15×15 cm (acrylic or plywood) | lidar mount; holes drilled after the lidar arrives |
| 1/4"-20 UNC screw (not M6), ~plate thickness + 5–6 mm, e.g. SmallRig quick-release camera screw | camera to the top plate |
| 5 V fan (optional) | only if the Pi throttles under SLAM load |

## Total

Approx. **CHF 295** including shipping (all shops), plus CHF 48.50 for the optional camera (#8).

## Documentation

- [Romi 32U4 Control Board User's Guide](https://www.pololu.com/docs/0J69)
- [Romi Chassis User's Guide](https://www.pololu.com/docs/0J68)
- [Pololu blog: Building a Raspberry Pi robot with the Romi chassis](https://www.pololu.com/blog/663/building-a-raspberry-pi-robot-with-the-romi-chassis)
