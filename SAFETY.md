# Safety

Monolith is a hobby design, not a finished product and not a toy. You build and use it at your own risk.

**Battery**
- Use only a 3S LiPo (11.1 V). A 4S pack destroys the motors.
- Charge it outside the robot, in a fire-safe bag, on a balance charger, and stay with it. Never charge or use a swollen or damaged pack.
- Keep the 10 A fuse in place, in the red wire right after the switch. Never bridge it.
- Switch off and take the battery out when you are done. The program stops at 10.5 V, but the electronics keep drawing a little current until the switch is off, and that can ruin a LiPo.

**Wiring**
- Check every socket with a multimeter before you plug in a motor: data, 12 V, ground. A wrong order can destroy motors.
- Never connect an SC09 hand motor to 12 V, not even to set its number. It takes 6 V at most.
- Never connect USB to the ESP32 while the battery is on unless the Schottky diode is fitted.
- Switch off before you plug or unplug a motor.

**Moving parts**
- Keep fingers, hair and cables away from elbows, shoulders, hands and wheels.
- Keep the switch within reach. Stop in the app depends on a working program. The switch does not.
- When the robot cuts its motors' power, the arms drop.

**Where to use it**
- On the floor only. It cannot see an edge and will roll off a table.
- Flat ground, slopes up to 3°, at most 100 g in each hand.
- Nothing hot, sharp or liquid in the hands. Keep it away from young children and pets.
