# Assembly — build log

Step-by-step build of the robot, with photos. Each stage: what was done, photos, problems and
how they were solved, time spent.

Main step-by-step guide: [Pololu blog: Building a Raspberry Pi robot with the Romi chassis](https://www.pololu.com/blog/663/building-a-raspberry-pi-robot-with-the-romi-chassis)
(soldering and assembly order, encoder orientation, mounting the Pi). It was written for older Pi models;
differences for the Pi 4 and the lidar on top get noted in the stages below as they come up.
Reference: [Romi 32U4 User's Guide](https://www.pololu.com/docs/0J69),
[Romi Chassis User's Guide](https://www.pololu.com/docs/0J68).

Status: 🟢 robot assembled 2026-11-28/29; first power-up 2026-11-30 (see below).

---

## 0. Parts unboxed

All parts from the [BOM](bom.md) laid out together.

<!-- photo: docs/photos/YYYY-MM-DD-parts-overview.jpg (when all parts are here) -->

**2026-11-12 — batteries and charger** (BOM #6, #7): 2× eneloop 8× AA 2000 mAh NiMH and the
Panasonic BQ-CC63 8-slot charger. The robot uses 6 cells; the other 10 are spares for swapping
during testing.

| Delivered | Unboxed (tape measure in cm) | Charging |
|---|---|---|
| ![Battery packs and charger in boxes](photos/2026-11-12-batteries-delivered.jpg) | ![Batteries, charger and cable unboxed](photos/2026-11-12-batteries-unboxed.jpg) | ![Charger with 8 cells, green LEDs](photos/2026-11-12-batteries-in-charger.jpg) |

**2026-11-13 — lidar** (BOM #5): Slamtec RPLIDAR C1 with its 4-pin cable, the USB adapter board
and a USB cable — everything needed to connect it to the Raspberry Pi over USB.

| Delivered | In the box | Unboxed (tape measure in cm) |
|---|---|---|
| ![RPLIDAR C1 box](photos/2026-11-13-lidar-delivered.jpg) | ![Opened box: lidar, adapter board and cable in foam](photos/2026-11-13-lidar-in-box.jpg) | ![Lidar with cable, USB adapter board and USB cable](photos/2026-11-13-lidar-unboxed.jpg) |

**2026-11-16 — control board** (BOM #4): Pololu Romi 32U4 Control Board with its hardware bags
(headers, buzzer, standoffs, screws and nuts). The headers and buzzer still have to be soldered
— stage 1.

| Delivered | Top side (tape measure in cm) | Bottom side |
|---|---|---|
| ![Romi 32U4 Control Board in its antistatic bag](photos/2026-11-16-control-board-delivered.jpg) | ![Control board top side with hardware bags](photos/2026-11-16-control-board-top.jpg) | ![Control board bottom side with hardware bags](photos/2026-11-16-control-board-bottom.jpg) |

**2026-11-18 — chassis, encoders, regulator** (BOM #1, #2, #3): Pololu Romi chassis kit (base
plate, two motors in their clips, wheels with tires, ball caster, battery contacts), the Romi
encoder pair kit (two encoder boards, magnetic discs, headers) and the D36V28F5 5 V regulator
(reserve, see [D2](decisions.md#d2-power)). With this, all parts from the BOM are here.

| Delivered | Chassis kit | Encoders | Regulator |
|---|---|---|---|
| ![Chassis kit, regulator and encoders in their bags](photos/2026-11-18-tme-delivered.jpg) | ![Romi chassis kit unboxed](photos/2026-11-18-chassis-unboxed.jpg) | ![Encoder pair kit unboxed](photos/2026-11-18-encoders-unboxed.jpg) | ![5 V step-down regulator with headers](photos/2026-11-18-regulator-unboxed.jpg) |

**2026-12-01 — camera** (BOM #8, optional extension): Waveshare OV5640 5MP USB camera (B) with its
USB cable. Not mounted yet. **Returned (2026-12)** and replaced by a Logitech C920s (BOM #8), which has a
1/4"-20 tripod thread for mounting on the top plate.

| Front, with cable (tape measure in cm) | Back |
|---|---|
| ![USB camera board and cable, front side](photos/2026-12-01-camera-front.jpg) | ![USB camera board and cable, back side](photos/2026-12-01-camera-back.jpg) |

## 1. Soldering the 32U4 control board

Female 1×6 headers for the encoders, buzzer.

**2026-11-29** — joints of the 1×6 headers, seen from the bottom of the board.

| | |
|---|---|
| ![Row of six solder joints with flux residue](photos/2026-11-29-solder-joints-1.jpg) | ![Row of six solder joints](photos/2026-11-29-solder-joints-2.jpg) |

## 2. Encoders on the motors

Encoder boards on the back of the motors, magnetic discs on the shafts.

**2026-11-28**

| Encoder board with header, and the discs | Motor with encoder plugged into the control board |
|---|---|
| ![Encoder board with right-angle header next to two discs](photos/2026-11-28-encoder-board-and-discs.jpg) | ![Motor with encoder board connected to the control board header](photos/2026-11-28-motor-encoder-on-board.jpg) |

## 3. Chassis and motors

Motors, wheels and ball caster on the Romi chassis.

## 4. Battery contacts and control board

Battery contacts soldered, 32U4 board mounted on the chassis.

**2026-11-29**

| Control board and motors on the chassis | Battery compartment from below |
|---|---|
| ![Romi 32U4 board with both motors on the red chassis](photos/2026-11-29-board-on-chassis.jpg) | ![Underside of the chassis with the battery contacts](photos/2026-11-29-battery-compartment.jpg) |

## 5. First power-on and motor test

Batteries in, Pololu example firmware, both wheels and encoders checked.

<!-- short video/GIF: wheels turning -->

## 6. Raspberry Pi on the board

Pi mounted on standoffs, connected through the Pi header (power: see [D2](decisions.md#d2-power)).
The Pi sits upside down on the control board.

**2026-11-29**

| | |
|---|---|
| ![Raspberry Pi 4 mounted upside down on the control board](photos/2026-11-29-pi-mounted.jpg) | ![The mounted Pi seen from the back of the robot](photos/2026-11-29-pi-mounted-rear.jpg) |

## 7. Top plate and lidar

Top plate (~15×15 cm), RPLIDAR C1 mounted, USB to the Pi.

Drilling template: [romi-scale-top-down.pdf](reference/romi-scale-top-down.pdf) — Pololu's actual-size top view
of the Romi chassis with all general-purpose mounting holes and slots (chassis Ø 163 mm).
Print at **100 % / actual size** (not "fit to page"), check one dimension with a ruler, lay it on the plate
and center-punch the holes. Part of the chassis holes is covered by the 32U4 board; its hole positions are in the
[32U4 dimension diagram and drill guide](https://www.pololu.com/docs/0J69/3.11).
Exact dimensions: [DXF](https://www.pololu.com/file/0J1199/romi-chassis.dxf), 3D model:
[STEP](https://www.pololu.com/file/0J1298/romi-chassis-kit.step).
Camera goes at the front, **below the lidar scan plane** (under the plate).

Cut template for the top plate: [romi-top-plate-template.pdf](reference/romi-top-plate-template.pdf) — the chassis
in light grey, the T-shaped acrylic outline in black (wide part 106 × 34 mm with corners on 3.2 mm hole centres,
narrow part 57.4 × ~95 mm), and the six 2.3 mm holes for the standoffs to the chassis. In red, the holes to drill
for the parts on the plate, each with a centre-punch cross: lidar 4× Ø 2.7 mm (M2.5) on a 43 × 43 mm square centred
on the chassis centre (wheel axle midpoint), lidar body outline dashed; camera Ø 6.5 mm for the 1/4"-20 screw into
the C920s clip, on the centreline 12 mm behind the front edge (wide part = front). The 43 mm spacing comes from
third-party C1 mounts, not from the Slamtec drawing: check it on the lidar with a caliper before drilling.
A4 landscape with a 100 mm check bar. Printing note: Xreader on Linux Mint printed every version at 96 % whatever the settings;
printing the same PDF from Chrome's viewer gave the correct 100 mm.

**Top plate v2 (2026-12-14, replaces the T-shaped plate):** [romi-top-plate-v2-template.pdf](reference/romi-top-plate-v2-template.pdf).
Acrylic rectangle 56.0 × 150.0 mm (the Raspberry Pi's width), screwed onto the Pi with standoffs in the Pi's
4 mounting holes; the Pi stays plugged into the 32U4 board. Ends at ±75 mm from the axle, so the corners stay inside
the chassis rim (±75.7 mm at x = ±28 mm, from the Pololu chassis DXF). Holes, all from the wheel axle:
- Pi: 4× Ø 2.7 mm, 49 mm across; rear pair 29.3 mm behind the axle (the screws in the upper row of the 4-cell
  battery box, chassis hole row at 29.3 mm), front pair 58 mm ahead of it (28.7 mm in front of the axle).
- Lidar: 4× Ø 2.7 mm (M2.5), 43 × 43 mm square centred 44.5 mm behind the axle — as far back as possible while its
  front holes stay ~7 mm from the Pi rear holes (screw head vs standoff); body ends 2.7 mm before the rear edge.
- Camera: Ø 6.5 mm for the 1/4"-20 screw, on the centreline; marked from the camera itself, with the rear edge of
  the clip base between the lidar's front edge and 5 mm under the lidar. The screw goes in from below, so the
  Pi–plate standoffs must be taller than its head.
- Lidar on standoffs high enough that the scan plane clears the top of the camera (43 mm with the clip).

Payload centre of gravity (lidar 110 g, camera 162 g with clip and cable, plate ~30 g): about 20 mm behind the axle,
between the axle and the rear caster (64 mm behind the axle). The template is generated by
[`scripts/top_plate_v2_template.py`](../scripts/top_plate_v2_template.py) on top of the Pololu top view.

## 8. Complete robot

Finished robot from several sides; weight and dimensions.

---

## First power-up (2026-11-30)

Continuity check with a multimeter: no shorts. Firmware toolchain runs in a Podman container
([firmware/](../firmware/README.md)); `Blink` flashed, then `AutoTest` with the wheels in the air
(2 s per phase, motor power 100/300):

| Phase | Left (counts) | Right (counts) | Battery |
|---|---|---|---|
| left forward | 2870 | 0 | 8170 mV |
| right forward | 0 | 2727 | 8172 mV |
| both forward | 2797 | 2700 | 8172 mV |
| both back | −2787 | −2675 | 8168 mV |

Findings:
- Wheel assignment and directions are correct; both encoders count.
- About 1400 counts/s, roughly 1 rev/s (the nominal ~1440 counts/rev still has to be confirmed by turning a wheel by hand).
- Open loop, the left wheel is about 3.5% faster than the right — the "before" measurement for the PID replacement (M4 #4).
- Battery 8.17 V (6× NiMH) under load.

### Raspberry Pi and lidar (2026-11-30)

Pi 4 (8 GB) with Ubuntu Server 24.04 mounted on the control board and powered from the robot's battery
through the board (no separate USB supply). After several minutes: `get_throttled=0x0`, ~40 °C idle.
`i2cdetect -y 1` shows one device at 0x6B (the board's IMU), so the Pi's I²C bus reaches the board.
The RPLIDAR C1 appears as a CP2102N USB serial adapter; `sllidar_ros2` in a container
([ros/](../ros/README.md)) reports health OK and publishes `/scan` at 10 Hz, still without throttling.

---

## Lessons learned

<!-- What I would do differently. -->
