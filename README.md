# yx-accelerator

This is the overview for yx-accelerator, my own experiment ("eget forsøk") in Fysikk 2. It is a
model of a ring accelerator: a 14 mm steel ball runs in a clear PVC hose laid in a circle, and
eight electromagnets push it a little further each time it passes. Nothing here is charged or
relativistic, but the ball is held on a circular path by the wall of the hose in the same way a
particle in a synchrotron is held by magnets, and every coil has to switch on and off at the
right moment for the push to help instead of brake.

The physics I want to measure is the circular motion itself. At 10 m/s on a 251 mm radius the
ball has a centripetal acceleration of about 400 m/s², roughly 40 g, and the wall pushes on it
with about 4.5 N. The target is 10 m/s, with 15 m/s as a stretch goal that I will not promise in
the report. Everything has to fit on a 60 x 60 cm board, since that is what can be carried in
and out of the physics lab.

![The ring seen from above, with coils, gates and the electronics in the middle](Medialibrary/Byggeplan/fig6_ring_oppsett.png)

*Planned layout of the ring on the 60 x 60 cm board. The power electronics sit in the middle, and
every coil gets its own twisted pair out to it.*

The point of building it this way is that the same gates that time the coils also measure the
ball. Each coil has an infrared gate 30 mm in front of it, so the ESP32 gets eight timestamps per
lap for free. The distance between two gates along the ball's path is 0.1971 m, which turns every
pair of timestamps into a speed. A lap of data gives speed, lap time, centripetal acceleration and
the work each coil did, and letting the ball roll out with the coils off gives the friction.

## Project structure

The project is split into five parts:

- **Track.** Eight 3D-printed segments of 45 degrees each form a ring with the hose centreline at
  R = 250 mm. The hose (ID 16 / OD 18 mm) clicks into a groove 22 mm above the board. Each
  segment has a gap for a coil bobbin and a tower for an IR gate. One segment is a measurement
  segment with a second gate 80 mm before the coil.
- **Sensing.** Nine IR gates (940 nm LED and receiver) through 74HC14 Schmitt triggers, read by
  interrupts that store `micros()` in a ring buffer.
- **Power stage.** One IRFB4110 MOSFET per coil, driven by a TC4427 gate driver. Each coil has a
  UF5408 flyback diode and a 1.5KE36A TVS diode. Two 4 700 µF / 50 V capacitors deliver the
  current pulses, charged from the school's lab supply through an MBR20100CT Schottky diode.
- **Control.** A LOLIN D32 (ESP32) running Arduino-framework C++ in PlatformIO. The timing loop
  runs on core 1 and the display, encoder, commands and CSV output on core 0.
- **Measurement.** Sector speed, lap time, coil work and capacitor energy, logged as CSV over USB.
  Every number in the report is meant to come from at least 10 runs.

The build goes in that order as well: first a straight 210 mm prototype with one coil and four
gates, then the ring once the prototype has shown that a coil can actually speed the ball up.

## Key numbers

These are design values, not measurements.

| Quantity | Value |
|---|---|
| Hose centreline radius | R = 250 mm |
| Ball centre radius | r = 251 mm (the ball is pressed against the outer wall) |
| Lap length along the ball path | 1 577 mm |
| Gate to gate along the ball path | 0.1971 m |
| Measurement gate to P1 | 50.2 mm |
| Gate to coil centre | 30 mm |
| Ring outer / inner diameter | 542 mm / 458 mm, 29 mm margin to the board edge |
| Ball mass | about 11.2 g |
| Max coil pulse | 3 000 µs |
| Centripetal acceleration at 10 m/s | about 400 m/s² (40 g) |
| Wall force at 10 m/s | about 4.5 N |

The formulas behind them:

- Sector speed: v = 0.1971 m / Δt. Lap speed: v = 2π · 0.251 m / T.
- Centripetal acceleration: a = v² / r.
- Work from one coil on a rolling ball: W = 7/10 · m · (v_out² - v_in²). The factor is 7/10 and
  not 1/2 because a rolling solid sphere carries 2/5 of its translational energy as rotation.
- Energy taken from the capacitors: E = 1/2 · C · (U1² - U2²). Efficiency is W / E, and I expect
  only a few percent.

## Bill of materials

**Control and sensing**

| Part | Component |
|---|---|
| MCU | WEMOS LOLIN D32 (ESP32) |
| Display | 0.96" OLED, 128 x 64, SSD1306, I2C at 0x3C |
| Input (final build) | Rotary encoder with push button |
| Gates | 9 x 940 nm IR LED + 9 x IR receiver (20 of each bought) |
| Signal conditioning | 2 x 74HC14 (DIP-14, in sockets) |
| Emergency stop | LA38-11ZS: NC breaks 12 V to the drivers, NO goes to GPIO27 |

**Power stage**

| Part | Component |
|---|---|
| Switches | 8 x IRFB4110 + spare |
| Gate drivers | 4 x TC4427 (DIP-8, in sockets), two channels each |
| Gate protection | 100 Ω gate resistor, 10 kΩ gate-source and BZX85C15 15 V zener, soldered on the MOSFET legs |
| Coil clamp | 8 x UF5408 + 8 x 1.5KE36A |
| Energy storage | 2 x JCCON 4 700 µF / 50 V (more if the voltage sags over 15 % per pulse) |
| Reverse protection | MBR20100CT Schottky |
| Discharge | 4.7 kΩ across the capacitors (empties them in about 4 minutes) |
| Logic supply | 12 V adapter, at least 1 A, with DC socket and 5 A fuse |
| Wiring | 12 AWG silicone (UL3239) for the power loop, 28 AWG for signals |
| Coils | 0.7 mm enamelled copper wire, wound on printed bobbins |

**Passives from RS (late November)**

100 nF ceramic x 18, 10 µF x 25, IC sockets 8- and 14-pin, 2-pole screw terminals 5.08 mm x 20,
resistors (100 Ω x 40, 1 kΩ x 10, 4.7 kΩ x 10, 10 kΩ x 40, 100 kΩ x 10), red LED x 5, DC socket
x 5, BZX85C15 x 20 and M3 nylon standoffs x 10.

**Track and mechanics**

| Part | Component |
|---|---|
| Ball | 14 mm GCr15 chrome steel |
| Track | Clear PVC hose, ID 16 / OD 18 mm, about 1 572 mm in the ring |
| Ring | 7 x `ringsegment_standard.stl` + 1 x `ringsegment_maaling.stl` |
| Bobbins | 9 x `spolekropp.stl` (8 + 1 spare), 23.2 mm long |
| Joints | 24 pins of 1.75 mm filament, three per joint |
| Prototype | `prototype_rett_210mm.stl`, gates at -80, -30, +40 and +90 mm from the coil |
| Board | 60 x 60 cm OSB, with 3.5 x 32 mm countersunk wood screws |

**Borrowed from school**

Variable lab supply up to 24 V, oscilloscope with 10x probe, multimeter and soldering station.

The full inventory with what is bought, what is on order and what waits until the prototype works
is in `Docs/Byggeplan.md`, phase 0.

## Repository layout

| Folder | Contents |
|---|---|
| `Docs/` | Build plan (`Byggeplan.md` and PDF), programming plan, prototype plan, how the system fits together, and the original shopping list |
| `3D prints/` | STL files, `LES_MEG.txt` with print settings and assembly, drilling plan for the board and `skruehull.csv` |
| `3D prints/generator/` | `make_ring.py`, the Python script (manifold3d) that generates every STL |
| `Medialibrary/` | Figures from the build plan and previews of the printed parts |
| `Programs/` | PlatformIO projects for the LOLIN D32 |

The documents in `Docs/` are written in Norwegian, since they are my working notes for the school
project.

## Development log

**November 2026**

- **November 3:** First shopping list and dimensioning. The first plan was a heat-bent acrylic
  tube with ring diameter 50 cm and eight coils of about 150 turns. Calculated starting values
  were about 0.56 Ω and 430 µH per coil, about 33 A after 1 ms at 24 V, and 0.17 T in the coil
  centre at 30 A. The power estimates (about 50 W at 10 m/s) rest on an assumed friction factor of
  0.02 and 2 % efficiency, so they are placeholders until the coast-down test. The shopping list was
  checked against the AliExpress pages that day and the parts were ordered in early November,
  together with a prototype plan for one coil stage on a straight track.

- **Mid November:** The track changed from bent acrylic to a clear PVC hose clicked into a 3D
  printed groove, and the 3D model went through three versions. The segments are modelled straight
  and then bent with theta = x/R, which made a problem visible: bending squeezes the inner side by
  a factor (R - y)/R, so holes and gaps on the inside of the ring come out narrower than drawn.
  Version 3 pre-warps every local cut with x' = xc + (x - xc) · R/(R - y) so that it comes out
  right after bending. Several version 1 segments were already printed, so version 3 keeps the
  version 1 pin holes, and the bobbin was shortened to 23.2 mm so it fits in both.

  The joints between segments are three pins of 1.75 mm filament per joint, 24 in total. They
  keep the groove height and the hose in line without glue, which means the ring can come apart.

  ![Measurement segment and coil bobbin](Medialibrary/3D/forhandsvisning.png)

  *The measurement segment with the coil gap and its two IR gates, and a coil bobbin. The bobbin
  in this preview is the earlier 24 mm version; the one in `3D prints/` is 23.2 mm.*

- **November 19:** Drilling plan for the 60 x 60 cm board, drawn at A3 for the construction
  department (bygg og anlegg) to pre-drill. Hole coordinates are given from the lower left corner
  and are also in `skruehull.csv`. The ring itself can be screwed down at school while the hose and
  electronics stay at home. Steel screws are fine as long as they are around 5 cm from the coils.

  ![Drilling plan for the 60 x 60 cm board](Medialibrary/3D/borplan_plate_600x600.png)

  *The drilling plan handed to the construction department.*

- **Measurement strategy:** I first asked whether one measurement per lap would be enough. It is
  not the best use of the hardware. Since every coil already needs a gate in front of it, the gate
  timestamps give eight sector speeds per lap with no extra parts. One extra gate, 50.2 mm before
  P1 in the measurement segment, gives an independent speed over a short distance once per lap.
  That is 9 gates out of the 20 IR pairs I bought, which leaves spares for the prototype.

- **November 23:** Everything from AliExpress had arrived, so I wrote the full build plan in nine
  phases, from checking the parts to measurements for the report, with breadboard and perfboard
  figures drawn for the boards I actually have. Two pin choices changed while checking the LOLIN
  D32 header: GPIO35 is not broken out on the D32, so gate P8 moved to GPIO14 with 1 kΩ in series,
  and GPIO0, 5, 14 and 15 are kept away from the coils because they can pulse or sit high while the
  ESP32 boots.

  The bending analysis suggested that the inner LED holes on version 1 might be too narrow. I
  tested every segment instead of trusting the model: the LED goes all the way into every
  inner hole, including the double gate on the measurement segment. No drilling needed.

- **November 26:** RS order for everything the AliExpress order had missed: decoupling
  capacitors, IC sockets, screw terminals, resistors and 15 V zener diodes. The zener goes from gate
  to source on every MOSFET. When the coil switches off, the drain rises to about the supply plus
  40 to 50 V, and some of that couples back to the gate, which only tolerates about 20 V. Female
  headers for the D32 were missing from the first plan, and I got them from school.

  ![Power block with capacitors, Schottky diode and one coil channel](Medialibrary/Byggeplan/fig5_kraftblokk.png)

  *The power block after the change, with the 15 V zener next to the gate resistors on the MOSFET.*

  The display question was settled at the same time. I have two OLED screens, but both are fixed
  at I2C address 0x3C with no address jumper, so only one can be on the bus. The final build uses
  one 0.96" screen with two pages, switched with a rotary encoder. My teacher pointed out that the
  coil wire has to be lacquered. The wire I bought is enamelled copper, so it is.

**December 2026**

- **December 4:** Repository created, with the first PlatformIO project,
  `Programs/ESP32 accelerator board checker`, set up for the LOLIN D32.

- **December 5:** Programming plan written, twelve steps from V0 to V11. It describes what each
  step must do, which functions and libraries it needs and how to test it, but not the code
  itself. I write the code. The plan uses PlatformIO and the Arduino framework instead of
  MicroPython, because the timing does not leave room for garbage-collection pauses: at 10 m/s the
  ball covers the last 25 mm before the coil centre in 2.5 ms, and 1 mm is 0.1 ms.

- **December 7:** `platformio.ini` set up with the display and encoder libraries, the ESP32
  exception decoder and `log2file`. Added a practice program to the programming plan that blinks
  an LED without `delay()`, as a way into C++ coming from Python.

  By now the printed ring is assembled. The eight segments are joined with the filament pins and
  numbered on the underside, with an arrow at each joint, so they always go back together in the
  same order.

  ![The printed ring assembled and seen from below, segments numbered 1 to 8](Medialibrary/Construction/ring-assembled-underside.jpg)

  *The ring upside down. Each segment has its number, and the arrows show which segment comes
  next.*

  The ring was then screwed down to the board in the construction department's workshop at school,
  so only the hose, the gates and the electronics are left to mount.

  ![Screwing the ring to the 60 x 60 cm board](Medialibrary/Construction/ring-screwed-to-board.jpg)

  *Screwing the segments to the OSB board.*

## Planned

- Phase 1 on the breadboard: V0 to V3, display, gates on interrupts and speed as CSV
- Wind the first coil and test the driver stage with an LED as load
- First shot on the straight prototype at school, with the lab supply and oscilloscope
- Buy about 80 m more coil wire, more 4 700 µF capacitors and more 12 AWG once the prototype has
  shown what the ring needs
- Mount the hose, coils and gates on the ring, test all nine gates by pushing the ball round by
  hand, then run the coils
- Electronics box with a raised panel for the display and encoder
- Measurement series for the report: speed per sector, lap by lap, at several voltages, and a
  coast-down run for friction

## Safety

The capacitors can hold 24 V and several joules long after the supply is off, so the voltage is
measured before anything is touched, and a 4.7 kΩ resistor discharges them. In the final box a red
LED shows when they are still charged. The emergency stop cuts 12 V to the gate drivers in hardware, and the
firmware also turns every output off. In code, no pulse is longer than 3 ms, no pulse starts
without a valid speed, every output is forced low first thing in `setup()`, and if no gate fires
for 1 s everything is switched off and disarmed. First pulses through a real coil happen at school
at low voltage, with goggles on.

## Notes on error and uncertainty

Every number above is calculated, not measured. Gate positions come from the 3D print and are
uncertain by about ±0.5 mm, which is about 0.5 % on the sector speed and 1 to 1.5 % on the 50 mm
measurement stretch. The interrupt latency is a few microseconds against a sector time of about
20 ms at 10 m/s, so timing is not expected to dominate. The largest uncertainty will probably be
the spread between runs, which is why every value is taken from at least 10 runs. a = v²/r assumes
constant speed, and in the sectors where a coil is pulling the ball also has tangential
acceleration. That is a limitation to state in the report, not something the setup removes.

## Licence

The repository is MIT licensed (see `LICENSE`).
