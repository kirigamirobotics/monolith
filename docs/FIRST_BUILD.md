# Build in stages

This plan finds problems early, while they are cheap to fix. **Do not go on to the next stage until every box is ticked.** If something fails, stop, and open an issue with a photo or a measurement.

## Stage 1: buy little, measure first

Buy **one** ST3215, **one** SC09, **one** omni wheel, one 6 V regulator, the 5 V regulator, the servo adapter, the ESP32, the motion sensor, the fuse holder and a few screws and inserts. Leave the other motors for later.

- [ ] Omni wheel is 26 mm wide or less, with a 4 mm bolt through it. Otherwise do not print the feet.
- [ ] SC09: body 23.2 x 12 x 25.5 mm, and its ears, shaft and cable match the palm. Otherwise do not print the palms.
- [ ] Fuse holder fits the electronics tray, and the switch is rated for at least 10 A at 12 V DC.
- [ ] An M2 x 6 screw bites in the motor's case without touching anything inside.

## Stage 2: print three test pieces

- **Foot:** `foot_tray_L`, `foot_deck_L`, `heel_roller_L`, `wheel_disc_L`, `tyre_L`, `wheel_cap_L`
- **Shoulder:** `shoulder_bracket_L`, `arm_bracket_L`, `shoulder_cap_front_L`, `shoulder_cap_back_L`
- **Phone holder:** `head_plate`, `tilt_cradle`, both `phone_jaw`, `jaw_pad`, `jaw_knob`, `back_pad` and `rest_pad` pairs

- [ ] The motor slides into the foot deck, shoulder bracket and arm bracket without force, and its screw holes line up.
- [ ] The shaft plate's four holes line up with the brackets and the wheel disc.
- [ ] An insert sits straight and holds when you pull on its screw.
- [ ] The tyre stays on the disc, and the cover and the caps snap in and come out again.
- [ ] Toe wheel and heel roller spin freely.
- [ ] The brackets do not crack or bend visibly when you push with about 1 kg.
- [ ] The phone holder keeps an old phone when you shake it over a cushion.

## Stage 3: electronics on the table, no motors

Steps 2 to 5 of [ASSEMBLY.md](ASSEMBLY.md). Use a bench power supply at 12 V, limited to 1 A, if you can. Otherwise start with a 2 A or 3 A fuse in the holder.

- [ ] No short circuit between 12 V and ground before you switch on.
- [ ] All six splitter sockets: 12 V between middle and right. Data is the left pin.
- [ ] 5 V regulator gives 5 V, 6 V regulator gives no more than 6.3 V without a load.
- [ ] **The adapter's TX and RX pins read 3.3 V or less.** Measure before you connect them to the ESP32. 5 V can damage it.
- [ ] The setup page loads the program and the motion sensor answers.
- [ ] With USB connected and the battery off, there is no voltage at the regulator's output.

## Stage 4: first motors

- [ ] One ST3215 gets its number and answers.
- [ ] One SC09, **behind its 6 V regulator**, gets its number and answers.
- [ ] **Both on the same line at once, and both still answer for 10 minutes.** If it fails, stop here and fix it before you buy more motors.

Now buy the rest. Put in the 10 A fuse.

- [ ] All 12 motors answer together on the table.

## Stage 5: assemble

Follow [ASSEMBLY.md](ASSEMBLY.md). After each joint, move it by hand through its whole range.

- [ ] No cable is pulled tight or pinched in any position, and no part touches another.

## Stage 6: teach it

Setup page, steps 3 to 7, with the robot on a stand and its wheels free.

- [ ] Every joint moves the way you taught it, and by about the right amount.
- [ ] The setup page shows the right lean when you tilt the robot.

## Stage 7: safety functions, wheels still free

Leave careful speed on. Connect the app.

- [ ] Stop in the app stops the wheels and holds the joints.
- [ ] Turning the phone's Bluetooth off stops the robot.
- [ ] Closing the app stops the robot.
- [ ] Unplugging one motor's cable makes it cut the power of all motors. Hold the arms first.
- [ ] Tilting it more than 25° cuts the power of all motors.
- [ ] The power switch stops everything.

## Stage 8: on the floor

Flat, hard floor, 2 m of free space, one person beside it. Careful speed.

- [ ] It stands for 5 minutes without shaking or creeping.
- [ ] It drives 1 m and turns both ways. The app's distance is within 5% of your tape measure. If it is far off, the motor speed unit is wrong.
- [ ] It stays up when you press Stop while it drives.
- [ ] After 20 minutes of normal use no motor is above 60 °C, and no plug, lead or regulator is too hot to touch.
- [ ] No cracks, loose screws or slipping hubs.

## Stage 9: full speed

Only after three sessions without a surprise. Turn on full speed on the setup page and repeat stage 8.

- [ ] It stops from full speed without tipping, in about 4 cm.
- [ ] It crosses a 3 mm bump.
- [ ] Each hand holds 100 g for a minute.
- [ ] Battery life measured. The calculated value is 45 to 90 minutes.
