# Assembly guide

30 steps from printed parts to a standing robot.

> The pictures are computer-made images of the 3D design, not photos of a real machine. Small details in them can be wrong, so the text and tables win. Follow [FIRST_BUILD.md](FIRST_BUILD.md) alongside this guide: it says what to measure and check before each stage, and when to stop.

Left and right always mean the robot's own left and right.

## Motors and their numbers

| Number | Joint | Motor |
|---|---|---|
| 1, 2 | left wheel, right wheel | ST3215-HS |
| 3 | neck turn | ST3215 |
| 4 | neck tilt | ST3215 |
| 5, 8 | shoulder forward, left and right | ST3215 |
| 6, 9 | shoulder sideways, left and right | ST3215 |
| 7, 10 | elbow, left and right | ST3215 |
| 11, 12 | hand, left and right | SC09, **6 V at most** |

## Tools

- hex keys: 1.5, 2 and 2.5 mm, one 2 mm key long and one short. Button-head and socket-head sizes vary, so check that they fit your screws
- small Phillips screwdriver
- 7 mm spanner
- soldering iron and heat-shrink tube
- multimeter
- 1 mm foam tape, small cable ties, glue

All parts are in [`../hardware/bom.csv`](../hardware/bom.csv), all screws in [`../hardware/screws.csv`](../hardware/screws.csv).

## 1. Press the inserts into the printed parts

<img src="images/assembly/step_01.jpg" width="520" alt="Press the inserts into the printed parts">

- **Parts:** chassis and all other printed parts with 4 mm holes
- **Screws:** 48 x M3 heat-set insert, up to 5 mm long, 2 x M3 heat-set insert, 3 mm long, for the electronics tray
- **Tool:** soldering iron, about 220 °C

1. The photo shows the chassis with its four front inserts. Every printed part with 4 mm holes gets the same treatment.
2. The four square pegs under the chassis are part of the print. Later they sit above the battery and stop it from moving up.
3. Set the insert on the hole. Hold the iron upright, straight above it, and push slowly until the insert sits level with the surface.
4. The two inserts for the electronics tray must be 3 mm long. All others can be up to 5 mm.

> Let each part cool before you touch the brass.

## 2. Screw the boards onto the tray

- **Parts:** electronics tray, splitter board, Waveshare Bus Servo Adapter (A)
- **Screws:** 8 x M2 x 6 self-tapping
- **Tool:** small Phillips screwdriver

1. Hold the tray with its two feet at the bottom. The splitter board goes on the left, the servo adapter on the right.
2. Fix each board with four screws.
3. Put both yellow jumpers in position A.

**Splitter board: what joins what**

| Pin of each socket, from the front | Joined to | Wire colour in this guide |
|---|---|---|
| left | data, all six sockets together | white |
| middle | 12 V, all six sockets together | red |
| right | ground, all six sockets together | black |

**Servo adapter: what you use**

| Part | Use |
|---|---|
| second servo socket, pins D V G | cable from the splitter |
| pins TX, RX, GND | wires from the ESP32 |
| two yellow jumpers | position A, UART to servo |

Real parts: [Waveshare Bus Servo Adapter (A)](https://www.waveshare.com/product/robotics/drivers-sensors/drivers/bus-servo-adapter-a.htm)

> The jack, the screw terminal and the USB-C socket of the adapter stay empty while the robot runs on its battery.

## 3. Fit the small parts on the back

- **Parts:** XIAO ESP32-S3, 5 V regulator, BNO085 motion sensor, fuse holder with 10 A fuse, 1N5817 diode
- **Screws:** 2 x cable ties for the fuse holder
- **Tool:** soldering iron, foam tape

1. Fix the three small boards with foam tape on their raised pads and the fuse holder with two cable ties.
2. Solder the wires of the table. Every wire goes to the pad with that name on the board.
3. Put heat-shrink tube over the diode. Its stripe faces the ESP32.
4. Lead the three wires for the servo adapter over the top edge of the tray.

**Wires on the back of the tray**

| From | To | Wire |
|---|---|---|
| 5 V regulator, VOUT | diode, end without the stripe | red |
| diode, end with the stripe | ESP32, 5V | red |
| 5 V regulator, GND | ESP32, GND | black |
| ESP32, 3V3 | motion sensor, VIN | red |
| ESP32, GND | motion sensor, GND | black |
| ESP32, D10 | motion sensor, SCL | yellow |
| ESP32, D9 | motion sensor, SDA | white |

**Wires to the front of the tray, connected in step 4**

| From | To | Wire |
|---|---|---|
| 5 V regulator, VIN | splitter, 12 V rail | red |
| 5 V regulator, GND | splitter, ground rail | black |
| ESP32, D8 | servo adapter, TX | yellow |
| ESP32, D7 | servo adapter, RX | white |
| ESP32, GND | servo adapter, GND | black |

Leave SHDN on the regulator empty. Leave 3Vo and the other pins of the motion sensor empty. The regulator has its pin names on the back.

Real parts: [Seeed XIAO ESP32S3](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/), [Pololu D36V6F5 regulator](https://www.pololu.com/product/3792), [Adafruit BNO085](https://www.adafruit.com/products/4754)

> Test the regulator alone first: with 12 V at its input, the multimeter must show 5 V at its output. Only then connect the ESP32.

## 4. Connect the front of the tray

- **Parts:** short 3-wire cable, wires from the back
- **Screws:** none
- **Tool:** soldering iron, multimeter

1. Plug the short cable into the lower right socket of the splitter and into the second socket of the servo adapter.
2. Push the three signal wires onto the adapter pins. RX goes to RX and TX goes to TX, not crossed.
3. Solder the power wires to the rails of the splitter.
4. Solder the battery lead: XT60 plug, red wire to the rocker switch, switch to the fuse holder, fuse holder to the 12 V rail. The black wire goes from the XT60 plug straight to the ground rail. Lead the wires through the switch opening of the back plate first if your plugs or joints do not fit through it later.

**Short cable, one wire per pin**

| Splitter, lower right socket | Servo adapter, second socket | Wire |
|---|---|---|
| left pin, data | D | white |
| middle pin, 12 V | V | red |
| right pin, ground | G | black |

**Signal wires from the ESP32**

| ESP32 | Servo adapter | Wire |
|---|---|---|
| D8 | TX | yellow |
| D7 | RX | white |
| GND | GND | black |

**Power wires on the splitter**

| From | To | Wire |
|---|---|---|
| fuse holder, output | 12 V rail | red |
| XT60 plug, minus | ground rail | black |
| 5 V regulator, VIN | 12 V rail | red |
| 5 V regulator, GND | ground rail | black |

> **Warning:** Before you plug in any motor, check all six splitter sockets with a multimeter. From left to right each one must read data, 12 V, ground. A wrong order can destroy the motors.

## 5. Test the electronics and number the motors

Do this on the table, before any motor goes into the robot. Every motor leaves the factory with the same number, and you cannot tell them apart once they share a cable.

- **Parts:** finished electronics tray, all 12 motors, one of the two 6 V regulators, battery or a bench power supply
- **Tool:** multimeter, computer with Chrome or Edge, USB-C cable that carries data

1. With everything unplugged, measure between 12 V and ground on the splitter. There must be no short circuit.
2. Switch on without any motor. Every splitter socket must read 12 V between its middle and right pins, and the ESP32's 5V pin about 4.5 to 5 V. Switch off.
3. Connect the ESP32 by USB, open `monolith-setup.html` from your downloaded copy of [monolith-firmware](../../../../monolith-firmware), and load the program.
4. Plug one ST3215 motor into the splitter, switch on, give it its number on the setup page, switch off, and write the number on the motor. Repeat for numbers 1 to 10.
5. For numbers 11 and 12, put the 6 V regulator between the splitter and the SC09 motor, wired as in the table of step 20. Measure 6 V at its output before you plug in the motor.
6. Connect all 12 motors at once and check that the setup page finds every number.

> **Warning:** an SC09 takes 6 V at most. Never plug one into the splitter or the servo adapter without the regulator. 12 V destroys it.

## 6. Screw the leg core to the foot deck

<img src="images/assembly/step_06.jpg" width="520" alt="Screw the leg core to the foot deck">

- **Parts:** foot deck, leg core
- **Screws:** 2 per foot: M3 x 10 button head
- **Tool:** 2 mm hex key

1. Lay the foot deck on its side. The leg core goes against the other side of it.
2. Put the two screws in from below, left and right of the round cable hole.
3. Do the same with the other foot. The two feet are mirror images.

> Do this before the wheel motor goes in. The motor covers these screws.

## 7. Fit the wheel motor

<img src="images/assembly/step_07.jpg" width="520" alt="Fit the wheel motor">

- **Parts:** ST3215-HS motor, ID 1 left, ID 2 right
- **Screws:** 4 per foot: M2 x 6 self-tapping, with washer
- **Tool:** small Phillips screwdriver

1. Plug the long wheel cable into the motor first.
2. Lead the cable through the round hole and up inside the leg core until the plug comes out at the top.
3. Slide the motor into the foot deck from the inside, shaft plate facing out, and fix it with four screws.

> The wheel motors are the ST3215-HS type. All other large motors are plain ST3215.

## 8. Fit the toe wheel and the heel roller

<img src="images/assembly/step_08.jpg" width="520" alt="Fit the toe wheel and the heel roller">

- **Parts:** foot tray, omni wheel, heel roller
- **Screws:** 1 per foot: M4 x 40 with lock nut, 1 per foot: M3 x 25 socket head
- **Tool:** 2.5 mm hex keys, 7 mm spanner

1. Push the M4 bolt through the side of the tray and the omni wheel. Tighten the lock nut only until the wheel still turns freely.
2. Push the M3 x 25 screw through the hole on the inner side of the foot and through the heel roller. It cuts its own thread in the far side.

> Both must spin with a flick of the finger.

## 9. Put the foot deck on the tray

<img src="images/assembly/step_09.jpg" width="520" alt="Put the foot deck on the tray">

- **Parts:** foot deck with motor and leg core, foot tray
- **Screws:** 4 per foot: M3 x 8 button head
- **Tool:** 2 mm hex key

1. Lower the deck onto the tray.
2. Two screws go in from the top, just behind the toe wheel.
3. Two screws go in from the inner side of the foot, one at the front and one at the back.

## 10. Fit the rear wheel

<img src="images/assembly/step_10.jpg" width="520" alt="Fit the rear wheel">

- **Parts:** wheel disc, tyre, wheel cover with amber ring
- **Screws:** 4 per wheel: M3 x 6 button head
- **Tool:** 2 mm hex key

1. Screw the disc onto the round shaft plate of the motor.
2. Stretch the tyre over the disc. The rib inside the tyre sits in the groove.
3. Push the cover in until it snaps.

> To take the wheel off later, hook the cover out through its holes.

## 11. Screw on the leg plates

<img src="images/assembly/step_11.jpg" width="520" alt="Screw on the leg plates">

- **Parts:** two leg plates per leg, inner and outer
- **Screws:** 2 per plate: M3 x 8 button head
- **Tool:** 2 mm hex key

1. Put one plate on each side of the leg core.
2. Fix each plate with two screws.

> Check that the cable still moves freely at the top of the leg.

## 12. Screw the hips onto both legs

<img src="images/assembly/step_12.jpg" width="520" alt="Screw the hips onto both legs">

- **Parts:** hips, both legs
- **Screws:** 4 x M3 x 12 button head
- **Tool:** 2 mm hex key

1. Lead one wheel cable up through each side of the hips.
2. Put the hips on the two leg cores.
3. Put the screws in from inside the hips, two per leg. The photo shows two of the holes. The other two are behind the front wall.

> Leave the holes in the four corner blocks empty. They are for the next step.

## 13. Fit the belt and the chassis

<img src="images/assembly/step_13.jpg" width="520" alt="Fit the belt and the chassis">

- **Parts:** amber belt, chassis
- **Screws:** 4 x M3 x 12 button head
- **Tool:** 2 mm hex key

1. Lay the amber belt on the hips and put the chassis on top.
2. Pull both wheel cables up into the chassis.
3. Put four screws in from inside the chassis, one in each corner of the floor. They go through the belt into the hips.

> Let the two plugs hang out of the front opening so that they stay out of the way.

## 14. Fit the shoulder and neck motors

<img src="images/assembly/step_14.jpg" width="520" alt="Fit the shoulder and neck motors">

- **Parts:** ST3215, ID 5 left shoulder, ST3215, ID 8 right shoulder, ST3215, ID 3 neck
- **Screws:** 4 per motor: M2 x 6 self-tapping
- **Tool:** small Phillips screwdriver

1. Put the motors in from inside the chassis, shaft plates facing out.
2. Fix each shoulder motor with four screws. Two of them sit beside the shaft plate.
3. Fix the neck motor from the top with four screws.

> Robot left and right are always seen from the robot itself, not from you.

## 15. Screw on the shoulder brackets

<img src="images/assembly/step_15.jpg" width="520" alt="Screw on the shoulder brackets">

- **Parts:** shoulder bracket, left and right
- **Screws:** 4 per side: M3 x 6 button head
- **Tool:** 2 mm hex key

1. Put the bracket on the shaft plate of the shoulder motor.
2. Tighten the four screws crosswise.

> Do this before the next motor goes in. That motor covers these screws.

## 16. Fit the shoulder-sideways motors

<img src="images/assembly/step_16.jpg" width="520" alt="Fit the shoulder-sideways motors">

- **Parts:** ST3215, ID 6 left, ST3215, ID 9 right
- **Screws:** 4 per side: M2 x 8 self-tapping, with washer
- **Tool:** small Phillips screwdriver

1. Slide the motor into the shoulder bracket from below, shaft plate facing the front.
2. Fix it with two screws at the front and two at the back.

## 17. Put the tray into the chest and plug in

- **Parts:** finished electronics tray, cables from the motors
- **Screws:** 2 x M3 x 6 button head
- **Tool:** short 2 mm hex key

1. Slide the tray in through the chest opening, one end first. Fix it from below with two screws through the battery opening.
2. Plug the cables into the splitter as in the table. The shoulder and wheel names are seen from the robot itself.
3. Connect each shoulder motor to the motor in its shoulder bracket.

**Splitter sockets, seen from the open front of the chest**

|  | Left | Middle | Right |
|---|---|---|---|
| **Top row** | right shoulder, ID 8 | neck turn, ID 3 | left shoulder, ID 5 |
| **Bottom row** | right wheel, ID 2 | left wheel, ID 1 | servo adapter (done in step 4) |

**Every socket**

| Left pin | Middle pin | Right pin |
|---|---|---|
| data | 12 V | ground |

> Go by the pin position, not by the wire colour. Real cables can have other colours.

## 18. Fit the elbow motor

<img src="images/assembly/step_18.jpg" width="520" alt="Fit the elbow motor">

- **Parts:** arm bracket, left and right, ST3215, ID 7 left, ST3215, ID 10 right
- **Screws:** 4 per arm: M2 x 8 self-tapping, with washer
- **Tool:** small Phillips screwdriver

1. Slide the motor into the arm bracket, shaft plate at the open end.
2. Fix it with two screws on this side and two on the other side.

## 19. Screw the arm onto the shoulder

<img src="images/assembly/step_19.jpg" width="520" alt="Screw the arm onto the shoulder">

- **Parts:** arm bracket with elbow motor, two round joint caps per arm
- **Screws:** 8 per arm: M3 x 6 button head
- **Tool:** 2 mm hex key

1. Put the two round ends of the arm bracket over the shaft plates of the shoulder motor.
2. Four screws at the front, four at the back.
3. Plug in the cable from the shoulder motor to the elbow motor.
4. Press a round cap into the centre hole on each side.

> Move the arm by hand. It must turn without touching the chest.

## 20. Join the forearm and the palm

<img src="images/assembly/step_20.jpg" width="520" alt="Join the forearm and the palm">

- **Parts:** forearm bracket, forearm core with 6 V regulator, palm
- **Screws:** 2 per hand: M3 x 10 button head
- **Tool:** 2 mm hex key

1. Solder the 6 V regulator: 12 V and ground from the elbow cable to VIN and GND, VOUT and GND to the hand motor. The data wire passes straight from one plug to the other. SHDN stays empty. Solder a 220 µF capacitor (10 V or more) across VOUT and GND, minus stripe to GND.
2. Measure the output before you connect the hand motor: it must read about 6 V.
3. Stick the regulator inside the forearm core with foam tape.
4. Put core, bracket and palm together.
5. Put the two screws in through the empty palm, at the bottom of the pocket.

| Hand cable | From the elbow motor | To the hand motor |
|---|---|---|
| data | data | data, straight through |
| power | 12 V to VIN | VOUT, 6 V |
| ground | GND | GND |

> Do this before the hand motor goes in. The motor covers these screws.

## 21. Fit the hand motor

<img src="images/assembly/step_21.jpg" width="520" alt="Fit the hand motor">

- **Parts:** SC09 motor, ID 11 left, ID 12 right
- **Screws:** 2 per hand: M2 x 6 self-tapping
- **Tool:** small Phillips screwdriver

1. Lead the motor plug up through the slot in the palm.
2. Push the motor into the pocket and screw down its two ears.

> The hand motor runs on 6 V from the forearm regulator. Never connect it to the 12 V bus directly.

## 22. Fit the fingers

<img src="images/assembly/step_22.jpg" width="520" alt="Fit the fingers">

- **Parts:** finger piece, finger hub
- **Screws:** 2 per hand: M2 x 5 self-tapping, 1 per hand: centre screw from the motor box
- **Tool:** small Phillips screwdriver

1. Slide the finger piece up over the motor.
2. Press the hub onto the toothed shaft.
3. Fit the centre screw first, then the two small screws.

> Before you press the hub on, turn the shaft by hand to about the middle of its travel, with the motor unpowered, and hold the fingers open. The motor turns 300° in all and the hand needs 62°. If the setup page says later that the motor cannot reach the whole range, take the hub off, turn the shaft and press it on again.

## 23. Screw the forearm onto the elbow

<img src="images/assembly/step_23.jpg" width="520" alt="Screw the forearm onto the elbow">

- **Parts:** forearm with hand, two round joint caps per arm
- **Screws:** 8 per arm: M3 x 6 button head
- **Tool:** 2 mm hex key

1. Put the two round ends of the forearm bracket over the shaft plates of the elbow motor.
2. Four screws outside, four inside.
3. Plug in the cable from the elbow motor to the forearm, then press the caps in.

## 24. Screw on the neck yoke

<img src="images/assembly/step_24.jpg" width="520" alt="Screw on the neck yoke">

- **Parts:** neck yoke
- **Screws:** 4 x M3 x 6 button head
- **Tool:** long 2 mm hex key

1. Put the yoke on the shaft plate of the neck motor.
2. Drop the four screws down the deep holes and tighten them.

> Do this before the tilt motor goes in. The motor covers these holes.

## 25. Fit the tilt motor and its cradle

<img src="images/assembly/step_25.jpg" width="520" alt="Fit the tilt motor and its cradle">

- **Parts:** ST3215, ID 4, tilt cradle
- **Screws:** 4 x M2 x 8 self-tapping, with washer, 8 x M3 x 6 button head
- **Tool:** 2 mm hex key, small Phillips screwdriver

1. Screw the cradle onto the motor with the four M2 screws, two on each side.
2. Put the motor between the arms of the yoke.
3. Fix it with four M3 screws on each side.
4. Plug in the cable from the neck motor.

## 26. Fit the phone holder

<img src="images/assembly/step_26.jpg" width="520" alt="Fit the phone holder">

- **Parts:** head plate, two jaws with knobs, black pads
- **Screws:** 4 x M3 x 8 button head, 2 x M3 x 12 hex head, in the knobs
- **Tool:** 2 mm hex key

1. Screw the head plate onto the cradle with four screws from the phone side.
2. Put a jaw on each side and turn the knobs only lightly. The jaws must still slide.
3. Glue the pads on.

## 27. Close the chest and the back

<img src="images/assembly/step_27.jpg" width="520" alt="Close the chest and the back">

- **Parts:** chest plate, back plate, rocker switch
- **Screws:** 8 x M3 x 8 button head
- **Tool:** 2 mm hex key

1. Snap the rocker switch into the back plate. It is already wired from step 4.
2. Lead the battery plug down into the battery bay.
3. Check every plug once more, then fix each plate with four screws.

The chest plate carries the lettering. Press the letters in with a little glue, or use a sticker.

> Leave the switch in the off position.

## 28. Get the battery ready

<img src="images/assembly/step_28.jpg" width="520" alt="Get the battery ready">

- **Parts:** Zeee 3S 2200 mAh LiPo battery with XT60 plug
- **Screws:** none
- **Tool:** none

1. Lay the yellow XT60 plug and the white balance plug flat on top of the battery, as in the photo.
2. The switch must be off.

> **Warning:** Only use a 3S battery. A 4S battery destroys the motors. Do not use a battery that is swollen or damaged.

## 29. Slide the battery in and close the door

<img src="images/assembly/step_29.jpg" width="520" alt="Slide the battery in and close the door">

- **Parts:** battery, battery door
- **Screws:** 2 x M3 x 8 button head
- **Tool:** 2 mm hex key

1. Connect the two XT60 plugs. They lie on top of the battery, under the floor of the chest.
2. Slide the battery in from the back until it touches the front stops. No wire may be caught between the battery and the rails.
3. Hook the door in at the bottom, close it and fix it with two screws at the top.

> For charging, take the battery out of the robot. Charge it in a fire-safe bag and stay with it.

## 30. Put the phone in

<img src="images/assembly/step_30.jpg" width="520" alt="Put the phone in">

- **Parts:** phone
- **Screws:** none
- **Tool:** none

1. Set the phone on the two lower lips.
2. Slide the jaws against it and tighten the knobs by hand.
3. Put the robot on the floor, not on a table, before you switch it on. It cannot see an edge.

> For the first start keep one hand on the switch and move one joint at a time, slowly.

## After the last step

The robot stays at careful speed and does not move until it has been taught its own body. Open `monolith-setup.html` again and follow steps 3 to 8 there, then continue with stage 6 of [FIRST_BUILD.md](FIRST_BUILD.md).

## Wiring at a glance

**Power:** battery, XT60 plug, rocker switch, 10 A fuse, 12 V rail of the splitter. The black wire goes from the XT60 plug straight to the ground rail.

| Cable | Cut to |
|---|---|
| Splitter to wheel motor, through the leg (2) | 350 mm |
| Splitter to shoulder forward (2) | 110 mm |
| Shoulder forward to shoulder sideways (2) | 140 mm |
| Shoulder sideways to elbow (2) | 150 mm |
| Elbow to 6 V regulator in the forearm (2) | 140 mm |
| Regulator to hand motor (2) | the motor's own cable |
| Splitter to neck turn | 100 mm |
| Neck turn to neck tilt | 200 mm |
| Splitter to servo adapter | 80 mm |

| ESP32 pin | Goes to |
|---|---|
| 5V, GND | 5 V regulator. The 1N5817 diode sits in the 5 V wire, stripe towards the ESP32 |
| D7, D8 | RX and TX of the servo adapter, RX to RX and TX to TX |
| D9, D10, 3V3, GND | SDA, SCL, power and ground of the motion sensor |

Never connect the power jack or screw terminal of the servo adapter while the battery is in use. Switch the robot off and take the battery out when you are done: the program stops the motors at 10.5 V, but the electronics keep drawing a little current until the switch is off.
