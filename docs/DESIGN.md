# Monolith design

**Design v3.5.** [STATUS.md](../STATUS.md) lists the computer checks and the limits.

This file is the source of truth. The app and the ESP32 program take their limits from sections 4, 5 and 9, and a test compares them. If the design changes, change this file first.

## 1. What it is

A home-printable humanoid with an open, mechanical look: metal-coloured brackets, motors in the open, a phone as its face. It stands on two legs and rolls on powered wheels in its feet, like motorised roller skates. Its hands open and close to hold light things. The phone's screen, camera, microphone, speaker and app are the brain. A small controller in the chest runs the motors and keeps the robot safe if the phone lags or disconnects.

| | |
|---|---|
| Height | 521 mm with the modelled phone (489 mm with a very small one, 529 mm with a very large one) |
| Weight with a 249 g phone | about 2.3 kg |
| Width | 209 mm across the arms, 181 mm across the wheels |
| Length | 206 mm |
| Printed parts | 71, at most 1.0 kg |
| Motors | 12 |
| Top speed | 0.33 m/s, limited in firmware |
| Parts cost | about US$426 plus the small parts marked "not priced" in [`../hardware/bom.csv`](../hardware/bom.csv) |
| Printer bed | at least 220 x 220 mm |

## 2. Fixed visual details

What the robot looks like, for anyone who draws, renders or changes it. All screws are black and small.

- **Head:** the phone itself, upright, with no frame round it. One metal jaw on each side at mid height with one long window, and two small metal rests under the phone. Behind it: a narrow metal back plate with one window, two black knobs, a metal cradle with a square window, and the tilt motor in the open. Each knob has a bolt head in its centre. Two small screws on each side of the cradle. The upper part of the phone's back is visible.
- **Neck:** one thin metal post. Its fork holds the head motor with four screws on each side.
- **Torso:** graphite, faceted. One metal chest plate with a screw in each corner, one metal back plate with a screw in each corner, three vent slots and one black rocker switch. Four small black screws on top, round the neck. Amber belt. Metal plates on the front and back of the hips. The front hip plate has no screws, the back one (battery door) has two near the top.
- **Arms:** black motors held in metal brackets. Shoulder bracket: two screws in front, two behind, one slot outside, one small window on top. Upper arm: one eight-sided window in front and one behind. Round black caps on the shoulder and elbow joints. Forearm: metal, one long window outside and one inside, one at the back.
- **Hands:** black, **3 fingers and 1 thumb**. The three fingers are one piece and swing together towards a fixed thumb. On the outer side of each hand: a small black plate with three small screws.
- **Legs:** black core between two metal plates. Each plate has two long windows and two screws.
- **Feet:** dark tray, metal deck, one long window on the inner side with the wheel motor behind it. One black omni wheel in each toe. One small black roller in each heel, 3 mm **above** the floor. One small round hole on the inner side of each foot, near the heel.
- **Wheels:** one outside each heel, 80 mm, black tyre, metal disc with a thin amber ring and **five round holes**.
- **Cables:** flat three-wire servo leads, white, red and black side by side, with cream plugs: one behind each shoulder, two at each elbow, one from the torso to the head.
- **Face:** near-black screen, two upright white rounded eyes, no mouth.

| Colour | Value |
|---|---|
| Metal-coloured parts | gunmetal `#8A8C91`, satin metallic. It is painted or filled plastic, **not real metal** |
| Torso, hips, foot trays | graphite `#3A3D42`, satin |
| Black parts | `#17181B` |
| Accent | amber `#FFA850`, plastic, **not a light**. There are no LEDs |

**Company name.** Always "KIRIGAMI" above "ROBOTICS", in capitals, in the Michroma typeface, black on metal: letters 6.6 mm tall on the chest and 5.4 mm on the back. Nowhere else. It is modelled as inlaid lettering, printed in a second colour or replaced by a transfer sticker of the same size.

**Motor stickers stay on.** Each arm, neck and wheel motor has the maker's small black sticker on its shaft side: WAVESHARE in yellow above a white line, then the model name in white and "Servo" in yellow (ST3215, or ST3215-HS on the wheels). SC09 hand motors have the same sticker with green text. The stickers in the model are redrawn after the makers' photos, so small print differs from the real ones.

**Inside the chest** (picture: `images/electronics_front.png`): black Waveshare servo adapter with yellow jumpers and a green screw terminal, green hand-soldered splitter board with six cream sockets, and behind them the black XIAO ESP32S3 with its metal shield, the small green Pololu regulator and the black BNO085 board. **Battery:** Zeee, silver pack with black foam above and below, a blue and black sticker on top and a yellow XT60 plug.

**It can** hold light, small things up to about 25 mm thick and 100 g, such as a card, a pen or a snack bar.

**It cannot** walk, lift a foot, bend the legs or waist, climb steps or jump. It cannot move one finger alone, move the thumb, turn the wrist, make a fist, point, or pick things up from the floor.

## 3. Versions

| Version | Change |
|---|---|
| 3.1 | part-by-part check of how everything is held and put together (section 8) |
| 3.2 | bought parts match the real products, wiring corrected (section 5) |
| 3.3 | lettering on the chest and back plates |
| 3.4 | details inside the chest: one wire per plug hole, the regulator's four pins, the print on the servo adapter |
| 3.5 | hips: a closed hollow under the battery floor is now solid. Supports inside it could never have been removed, and without them the floor would have sagged into the battery's space. Outside shape unchanged. Hand motors are numbered only behind their 6 V regulator |

## 4. Joints

Angles from the neutral pose (standing, arms down). All motors share one 12 V serial bus at 1 Mbps.

| ID | Joint | Motor | Range |
|---|---|---|---|
| 1, 2 | Wheel left, right | ST3215-HS, continuous mode | unlimited |
| 3 | Neck turn | ST3215 12 V | -80° to 80° |
| 4 | Neck tilt | ST3215 12 V | -18° (up) to 18° (down) |
| 5, 8 | Shoulder forward, left and right | ST3215 12 V | -50° (back) to 100° |
| 6, 9 | Shoulder sideways | ST3215 12 V | 0° to 100° |
| 7, 10 | Elbow | ST3215 12 V | 0° to 105° |
| 11, 12 | Hand, left and right | SC09, 6 V | 0° (open) to 62° (closed) |

**Motor direction in the model:** a motor turning counter-clockwise, seen from its shaft side, moves the joint in the positive direction of the table for IDs 1, 3, 6, 8, 10 and 12, and in the negative direction for IDs 2, 4, 5, 7, 9 and 11. For the wheels, positive means the robot rolls forward. For the neck turn, positive is towards the robot's left. Whether a rising motor position means counter-clockwise must be checked on each real motor, unloaded, before the arms are fitted.

A scan of 240 arm and head poses found no contact, both with the modelled phone and with a phone near the largest size (83.5 x 171 mm). A second scan of 1,620 poses with every screw head included also found no contact. Both scans used coarse steps, so move slowly at first. The shoulder stops at 100° forward and 0° sideways because beyond them one screw head on the arm would touch the corner of the chassis (v3.0 allowed 110° and -5°).

**Wave pose (checked):** shoulder forward 90°, shoulder sideways 88°, elbow swinging between 60° and 90°.

**Hand:** the motor sits in the palm. A small printed hub is pressed onto its shaft and screwed to the finger piece, so the fingers turn with the shaft. Open gap 27 mm at the pads. The firmware limits the motor to its rated torque (0.7 of 2.3 kg·cm), which gives about 3 to 4 N of pinch, and stops closing when the measured load rises.

## 5. Electronics

```
3S LiPo 11.1 V 2200 mAh -> XT60 -> rocker switch -> 10 A fuse -> splitter board (12 V)
   splitter, six sockets: right shoulder, neck, left shoulder / right wheel, left wheel, servo adapter
   splitter -> 5 V regulator -> Schottky diode -> ESP32-S3
Phone <- Bluetooth LE (or USB-C) -> ESP32-S3 -> UART -> servo adapter -> servo bus
                                    ESP32-S3 <- I2C <- BNO085 motion sensor
Elbow motor -> 6 V regulator in the forearm -> hand motor (same data line)
```

Pictures: `images/electronics_front.png`, `images/electronics_back.png`.

- **Plug order:** every socket reads **data, 12 V, ground** from left to right, seen from the front. This is the D V G print on the servo adapter. 12 V is always in the middle. Each wire sits in its own hole of the plug, 2.5 mm apart. **Before plugging in any motor, check every socket on the splitter with a multimeter**: a wrong order can destroy motors. The wires in the model are white for data, red for 12 V and black for ground. Waveshare does not publish the colours, so trust the pin position, not the colour.
- **Splitter board:** 33 x 33 mm prototype board, 2.54 mm grid, two rows of three sockets. One rail joins all six 12 V pins, one joins all six grounds, and the data link joins all six data pins on the back of the board.
- **Servo adapter:** the lead from the lower right splitter socket goes to its second servo socket. **Yellow jumpers in position A** (UART to servo), as Waveshare says for control from a microcontroller. Its power jack, screw terminal and USB-C stay empty in use. **Never power it from the jack as well.**
- **Diode:** a Schottky diode (1N5817) sits in the red wire from the 5 V regulator to the ESP32's 5V pin, **stripe towards the ESP32**, covered with heat-shrink tube. [Seeed requires a diode there](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/), because that pin is joined to USB power. Without it, the regulator could push current into a computer connected by USB while the battery is on.
- **5 V regulator:** four pins, SHDN, VIN, GND and VOUT, 2.54 mm apart. SHDN stays empty. VIN takes the red wire from the splitter. Both black wires (from the splitter and to the ESP32) share GND. VOUT feeds the diode. **Go by the labels on the back of the board**: Pololu's page does not state the left-to-right order, so the order in the model is a guess.
- **ESP32 pads used:** 5V from the diode, GND shared by the regulator, servo adapter and motion sensor, 3V3 to the motion sensor, D10 SCL, D9 SDA, D8 TX, D7 RX. Each wire goes to the pad with that name.
- **UART:** Waveshare says to connect RX to RX and TX to TX, not crossed. ESP32 pins in the model: D7 (GPIO44) RX, D8 (GPIO7) TX. The ESP32 can move these signals to other pins, so set them in firmware.
- **Motion sensor:** D9 (GPIO8) is SDA, D10 (GPIO9) is SCL, with 3.3 V and ground. Its reset and interrupt pins are not wired. Its address jumper is left as delivered, so expect 0x4A, and let the firmware also try 0x4B. The board stands upright on the back of the tray, chips facing the robot's back, pin row at the bottom. Read the axis directions from its own print and confirm them by tilting the robot by hand.
- **Separate chains:** power goes from the splitter to each chain, not through the servo adapter. All motors stalled would draw about 27 A in theory. The fuse and firmware must prevent that.
- **Voltage:** a full 3S pack is 12.6 V, exactly the motors' maximum. Never use a 4S pack. Stop at 10.5 V.
- **Battery life:** about 45 to 90 minutes. This is a calculated value.
- **Hand motors:** SC09 takes 4 to 6 V, and [Waveshare gives 6 V as its maximum](https://www.waveshare.com/wiki/SC09_Servo). 12 V destroys it, so never plug one into the splitter or the servo adapter, not even to set its number. It needs about 6 V, so each forearm holds a small 12 V to 6 V regulator. It is rated 600 mA and the motor draws 1 A if stalled, so the torque limit is not optional. Add a 220 µF capacitor beside it.
- **Mixed motor types:** the [SC and ST series](https://docs.waveshare.com/Servo_Communication_Protocol) use the same kind of data line, but store numbers in opposite byte order, and SC motors do not support synchronous read. Read the hands one at a time. Waveshare does not say outright that both types can share one line, so check this on the bench first.
- **To confirm on the bench:** the servo adapter's UART logic level (must suit the ESP32's 3.3 V), that the adapter runs from 12 V on its servo socket, and the pin order on the motors themselves.

| Cable | Length in the model | Cut to |
|---|---|---|
| Splitter to wheel motor, through the leg (2) | 301 and 293 mm | 350 mm |
| Splitter to shoulder forward (2) | 70 and 56 mm | 110 mm |
| Shoulder forward to shoulder sideways (2) | 85 mm | 140 mm |
| Shoulder sideways to elbow (2) | 94 mm | 150 mm |
| Elbow to hand regulator (2) | 94 mm | 140 mm |
| Regulator to hand motor (2) | 31 mm | use the motor's own 150 mm lead |
| Splitter to neck turn | 55 mm | 100 mm |
| Neck turn to neck tilt | 146 mm | 200 mm |
| Splitter to servo adapter | 46 mm | 80 mm |

Every cable was checked against every part in the neutral pose, and none touches. Waveshare sells spare leads in 300 and 900 mm ([5264-3PIN cable, 6 pieces](https://www.waveshare.com/sr-cable-5264-3pin.htm?sku=34171)). The two wheel leads need the 900 mm ones, cut down.

## 6. Parts list (for one robot)

| Qty | Part | Price | Basis |
|---|---|---|---|
| 8 | [Waveshare ST3215 servo, 12 V](https://www.waveshare.com/st3215-servo.htm?sku=33014) | $135.92 | $16.99 each |
| 2 | [Waveshare ST3215-HS](https://www.waveshare.com/product/robotics/motors-servos/st3215-hs-servo-motor.htm) | $43.98 | $21.99 each |
| 2 | [Waveshare SC09](https://www.waveshare.com/product/robotics/motors-servos/sc09-servo.htm) for the hands | $17.98 | $8.99 each |
| 2 | [Pololu D36V6F6 6 V regulator](https://pololu.com/product/3793) | $13.90 | $6.95 each |
| 1 | [Waveshare Bus Servo Adapter (A)](https://www.waveshare.com/product/robotics/drivers-sensors/drivers/bus-servo-adapter-a.htm) | $4.99 | listed |
| 1 | [Seeed XIAO ESP32-S3](https://thepihut.com/products/seeed-studio-xiao-esp32s3), 21 x 17.8 mm | $10 | estimate |
| 1 | [Adafruit BNO085 motion sensor](https://www.adafruit.com/products/4754), no. 4754, 25.6 x 22.7 mm | $29.50 | listed |
| 1 | [Pololu D36V6F5 5 V regulator](https://www.pololu.com/product/3792), 0.4 x 0.5 inch | $6.95 | listed |
| 2 | [Nexus Robot 14108 omni wheel, 48 mm, 39 g, 2 kg rating](https://www.robotshop.com/products/48mm-omniwheel-compatible-servos-lego-mindstorms-nxt) | $16.12 | $8.06 each |
| 1 | [Zeee 3S 2200 mAh shorty LiPo, 2-pack](https://www.ypc.co.uk/product/zeee-3s-lipo-battery-2200mah-11-1v-50c-shorty-battery-with-xt60-plug-2-pack/) 75 x 34 x 26.5 mm | $58 | £43.99, converted roughly |
| 1 | LiPo balance charger and fire-safe bag | $25 | estimate |
| 1 | Schottky diode 1N5817, 1 A, with heat-shrink tube | $1 | estimate |
| 1 | Fuse holder: [Littelfuse 0FHM0003ZXJC-F10](https://littelfuse.com/products/fuse-blocks-fuseholders-and-fuse-accessories/automotive-and-commercial-vehicle-fuse-holders/mini-fhm/0fhm0003zxjc-f10.aspx) with its 10 A fuse. Rocker switch: [E-Switch RA1113112R](https://www.digikey.com/en/products/detail/e-switch/RA1113112R/3778055) or any for a 19.4 x 13 mm cut-out (file the opening a little if it is tight). XT60, wire, 33 mm prototype board, six 5264 3-pin sockets | $18 | estimate |
| 1 | Screws and inserts: 172 screws, 50 M3 heat-set inserts, 2 M4 lock nuts, M2 washers. Full list in section 8 and `../hardware/screws.csv` | $15 | estimate |
| 1 | Double-sided foam tape 1 mm thick, small cable ties | $3 | estimate |
| 1 | PLA: about 330 g gunmetal, 360 g graphite, 225 g black, a little amber. TPU 95A: 65 g | $27 | estimate |
| 2 | 220 µF capacitor, 10 V or more, one beside each 6 V regulator | | not priced |
| 1 | Pack of 900 mm 5264 servo leads for the two wheel cables, see section 5 | | not priced |
| | **Total** | **about $426** | shipping, tax, paint and phone excluded |

Prices were read in late December 2026. The makers' pages give no body size for the fuse holder and no 12 V DC rating for the switch, so **measure the holder, and choose a switch rated for at least 10 A at 12 V DC**. The height of a plugged-in 5264 connector (12 mm above the board) is also an estimate. The omni wheel's width is not listed. The model assumes 26 mm, so **measure one before printing the feet**. SC09's body size (23.2 x 12 x 25.5 mm) and shaft (20 teeth, 3.95 mm) are from Waveshare, but its mounting ears, shaft position, cable exit and plug size are not listed. The model uses typical values, so **measure one before printing the palms**.

## 7. The phone holder

One holder takes many phones. Nothing is reprinted when the phone changes.

| | Fits |
|---|---|
| Width, with case | 64 to 84 mm |
| Height | 130 mm or more, up to about 171 mm checked |
| Thickness at the sides | up to about 11 mm |
| Camera bump | up to about 5 mm |

Covers most current phones from an iPhone mini to an iPhone Pro Max or Galaxy Ultra, held upright. No open foldables, and nothing much heavier than 250 g: the physics tests used a 249 g phone.

**How it works:** the phone stands on two padded rests. Two metal-coloured jaws with soft pads slide in from the sides along rails. Each locks with a black knob behind the head (an M3 screw into a metal insert). The jaw lips overlap the screen edge by about 3 mm, so the phone cannot fall forwards.
**To swap phones:** loosen both knobs, slide the jaws out, change the phone, push both jaws in evenly, tighten.
**Pads:** the jaw pads are made for a phone about 9 mm thick at the sides. For a thick case, print the pads without their front strip.
**Buttons and port:** the jaws hold the phone between about 37 and 87 mm from its bottom edge. Check that they do not press a side button on your phone. The space between the two rests is open for a charging cable.
**Cameras:** the front camera sees out. The rear camera is partly free but faces backwards.
**Before you trust it with your phone:** try the holder with an old phone over a cushion first, and check now and then that the knobs are tight.

**Link to the phone:** Bluetooth LE by default, or USB-C. The messages and the controller's own safety rules are in [PROTOCOL.md](../../../../monolith-app/blob/main/docs/PROTOCOL.md). USB-C is not built into the app yet.

## 8. Printing, finish and assembly

- PLA, 0.2 mm layers. Shoulder, arm, forearm and head brackets: 5 walls and 40% infill, because they are thin and carry load. Everything else: 3 walls, 20% infill. PETG is a tougher choice for the brackets and the fingers. Tyres, heel rollers, the eight round joint caps and all pads in TPU 95A.
- `../hardware/print_parts.csv` gives each part's size, weight, material and whether it needs supports. STL files are turned to the suggested print side.
- **Finish:** the renders show a satin metal look. Straight off the printer you will see layer lines. To match, sand to about 400 grit, prime, and spray satin gunmetal and graphite.

### How every part is held

Every printed and bought part was checked one by one: what stops it coming off, whether each screw has a seat, a hole and something to bite into, and whether a tool can reach it. Picture of the four places that changed most: `images/fit_check.png`. Rear wheel: `images/rear_wheel.png`.

| Part | Held by |
|---|---|
| Foot deck on foot tray | 4 screws per foot: 2 from the top, 2 through the inner side plate |
| Wheel motor | 4 screws through the outer plate of the foot deck |
| Rear wheel | 4 screws into the motor's shaft plate. Tyre: printed 0.3 mm tight, with a rib in a groove. Cover: 3 snap bumps. Amber ring: glue |
| Toe wheel | M4 x 40 bolt as axle, lock nut |
| Heel roller | M3 x 25 screw as axle. It goes in through a hole on the inner side of the foot and cuts its own thread in the far side |
| Leg core | 2 screws from the foot deck below, 2 from inside the hips above |
| Leg plates | 2 screws each |
| Hips | 4 screws from inside the chassis. They pass through the amber belt, which is clamped between the two |
| Battery | lies on two rails between side ribs and front stops. Two fins on the door and four posts under the chassis stop it sliding or lifting. About 0.5 mm of play |
| Battery door | hooks in at the bottom, 2 screws at the top |
| Front hip plate, shoulder frames | glue |
| Electronics tray | 2 screws from below, reached through the battery opening |
| Servo adapter, splitter board | 4 small screws each, on posts on the tray. The adapter's holes are 37 x 28 mm apart |
| ESP32, 5 V regulator, motion sensor | foam tape on raised pads on the tray |
| Fuse holder | two cable ties through slots in the tray |
| XT60 plug and balance plug | lie on top of the battery, under the chassis floor |
| Rocker switch | snaps into its cut-out |
| Chest and back plates | 4 screws each |
| Shoulder and neck motors in the torso | 4 screws each into the motor case |
| Shoulder bracket | 4 screws into the shoulder motor's shaft plate |
| Shoulder-sideways and elbow motors | 4 screws each, through the bracket into the motor case |
| Arm bracket, forearm bracket | 8 screws each, into both shaft plates of the motor they turn on |
| Round joint caps | soft TPU. A hollow stub on the back snaps into the centre hole of the bracket. Pull to remove |
| Forearm core and palm | 2 screws per hand clamp palm, forearm bracket and core together |
| 6 V regulator | foam tape, inside the forearm core |
| Hand motor | its pocket in the palm, plus 2 screws through its ears |
| Fingers | slide over the hand motor from below. A hub pressed onto the shaft and 3 screws lock them |
| Finger, thumb and phone pads | glue |
| Neck yoke | 4 screws into the neck motor's shaft plate, 8 into the tilt motor's two shaft plates |
| Tilt cradle | 4 screws into the tilt motor's case |
| Head plate | 4 screws into the cradle |
| Phone jaws | one knob each: a hex bolt through the jaw's slot into an insert |
| Lettering | printed in as a second colour, or a sticker |

### Screws

All 168 screws below are in the Blender file, each on its seat. `../hardware/screws.csv` lists them place by place.

| Qty | Screw | Where |
|---|---|---|
| 62 | M3 x 6 button head | 60 into the motors' metal shaft plates, 2 for the electronics tray |
| 30 | M3 x 8 button head | foot decks, leg plates, battery door, chest and back plates, head plate |
| 8 | M3 x 10 button head | foot decks to legs, hands |
| 8 | M3 x 12 button head | hips to legs, chassis to hips |
| 2 | M3 x 12 hex head | phone jaw knobs |
| 32 | M2 x 6 self-tapping, 8 of them with a washer | motors to the chassis, foot decks and palms, the two boards |
| 20 | M2 x 8 self-tapping with a washer | motors in the shoulder brackets, arm brackets and cradle |
| 4 | M2 x 5 self-tapping | finger hubs |
| 2 | centre screw from the hand motor's box | finger hubs |
| 2 | M3 x 25 socket head | heel roller axles (not counted in the 168) |
| 2 | M4 x 40 button head, with lock nut | toe wheel axles (not counted in the 168) |
| 50 | M3 heat-set insert for a 4 mm hole, up to 5 mm long | all M3 screws that go into plastic. The 2 in the tray must be 3 mm long |

Use **button-head** M3 screws. Taller heads do not fit in several places. The motor boxes include some M2 and M3 screws. This list assumes none, so there will be spares.

### Places that need care

- **Hands** (picture: `images/fit_check.png`): fit the two hand screws before the hand motor, because the motor covers them. One of them sits 0.15 mm above the motor's ear in the model, so check this on the real motor. The motor's plug passes up through a 9 x 5 mm slot. Slide the finger piece up over the motor, push the hub onto the shaft, then fit its three screws. The hub's hole is 3.8 mm for the 3.95 mm toothed shaft, so the teeth bite as the centre screw pulls it on. If it slips, use the plastic arm from the motor's box in place of the hub.
- **Joint caps:** print one first. If it is loose, a dot of removable glue. If it is too tight to push in, trim the stub.
- **Rear wheels**, from the foot outwards: motor on the foot deck, disc on the motor's shaft plate with four screws, tyre stretched over the disc, cover pushed in. Hook the cover out through its holes to reach the screws. If the cover is loose, a dot of removable glue.
- **Shoulder bracket:** screw it to the shoulder motor before the next motor goes into it, because that motor covers the screws.
- **Neck:** screw the yoke to the neck motor before the tilt motor goes in.
- **Electronics tray:** fit the boards outside the robot, then slide the tray in and fix it with a short hex key through the battery opening.

**Order:** inserts into all parts → electronics tray wired and tested on the table → servo IDs set one at a time → leg cores onto the foot decks, from below → wheel motors into the decks (they cover those screws) → omni wheels and heel rollers into the trays → decks onto trays → rear wheels → leg plates → hips onto the legs, from inside the hips → belt and chassis onto the hips → shoulder and neck motors into the chassis → shoulder brackets, then the motor inside each → boards onto the electronics tray, tray into the chassis, sliding one end in first → arm and forearm brackets, then the caps → forearm cores with their regulators → palms → hand motors → fingers and hubs → neck yoke, tilt motor, cradle, head plate and jaws → chest and back plates → battery and its door → phone last.

- **Screws on sloped faces:** the heads on the leg plates, battery door, chest plate and back plate (14 screws) sit straight while the face under them slopes a little. In the model one edge of the head overlaps the plastic by up to about 0.5 mm. On a real part the head touches on one side first. Tighten gently, or file a small flat.

## 9. Simulation results

Physics in MuJoCo 4.2, with weights and shapes from the CAD model and motor limits from the data sheets.

| Test | Result |
|---|---|
| Standing | stable, no drift |
| Drive 2 m and stop | 0.33 m/s, under 1 mm sideways |
| Emergency stop from full speed | 41 mm forwards, 12 mm in reverse |
| 60 emergency stops with random grip, weight, balance and up to 3° slope | 60 of 60 stayed up |
| Turn on the spot | about 80° per second |
| Slopes up to 11° | drives, stops and holds, tilting up to 5° at 11° |
| 13° slope | stays up, but cannot climb forwards |
| 3 mm bump | crosses at any speed |
| 5 mm bump | crosses at full speed only, stops upright when slow |
| 8 mm bump or more | stops upright, does not cross |
| Push at the chest: behind / side / front | 10 / 10.5 / 5.5 N |
| Push at the top of the head: behind / side / front | 3.5 / 4.5 / **3 N** |
| Grip: card, pen, block up to 200 g | all stayed held |

- **Use limits:** slopes up to 3°. In a later simulation it got stuck where a 5° ramp starts abruptly, but crossed ramps of 3° and 4°, so the slope results above hold only once it is on the slope. Carry at most 100 g in each hand. With 100 g in each hand held forward, 25% of the weight stays on the drive wheels. With 200 g it is 14%, so they may slip.
- **Weak point:** a push of about 300 g of force on the top of the phone from the front tips it backwards.
- The physics tests treat every bracket as rigid. They say nothing about whether a bracket bends or breaks.

## 10. What the simulation does not cover

Check these on your own robot:
- strength and stiffness of the thin brackets, screw holding and how well parts fit
- every snap and press fit: joint caps, wheel covers, tyres on the discs, finger hubs on the toothed shafts
- the hand motor's real ears, cable exit and plug, and how deep the motor cases take the M2 screws
- how well the jaws hold the phone, and in a fall
- motor heat, gear play, noise and real battery life
- how well the fingers hold real objects, and pad wear
- real grip and omni wheel behaviour, especially on carpet
- cable wear, snagging and how the cables really bend: the cables at the arms are in the open here
- Bluetooth delay with a real app

**First things to print:** the head holder, one shoulder with its upper arm, and one foot.

## 11. Safety

Use on the floor only: there is no edge sensor, so it can roll off a table. Charge the LiPo in a fire-safe bag, attended, and outside the robot. Keep fingers clear of the elbows, shoulders and closing hands. Nothing hot, sharp or liquid in the hands. It is not a toy for young children.

## Files

Print files, parts lists, Blender files and the CAD source are in [`../hardware`](../hardware). The [app](../../../../monolith-app), the [ESP32 program](../../../../monolith-firmware) and the [simulation](../../../../monolith-simulation) have their own repositories.

## Credits

See [THIRD_PARTY.md](../THIRD_PARTY.md).
