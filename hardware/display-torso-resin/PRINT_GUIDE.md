# Monolith torso and phone holder on the Anycubic Photon Mono 4 Ultra

Printers and resins vary, so check the fit of the first parts before you print the rest.

## Files

| File | What is in it | Size on the plate | Resin, without supports |
|---|---|---|---|
| `plate_2_chest.stl` | chest plate | 96 x 57 mm, 94 mm tall | 15 ml |
| `plate_1_phone_holder.stl` | head plate, two jaws, two knobs | 133 x 75 mm, 137 mm tall | 29 ml |
| `plate_3_chassis.stl` | chassis, the body behind the chest plate | 146 x 77 mm, 153 mm tall | 100 ml |
| `plate_4_neck.stl` | fixed neck, two shoulder frames | 135 x 71 mm, 111 mm tall | 61 ml |
| `plate_5_back.stl` | back plate, two shoulder covers, neck clamp, neck knob | 142 x 78 mm, 81 mm tall | 27 ml |
| `plate_6_stand.stl` | stand, belt | 145 x 80 mm, 136 mm tall | 55 ml |

All six plates are about 290 ml of resin. With supports and waste, plan for roughly 370 ml. That last number is an estimate, and the slicer shows the real one. Pictures: `preview.png` and `torso_preview.png`.

**This is a display model of the torso, for fit and looks.** The neck, shoulder covers and stand replace motors and legs. For the working robot, print the chassis and the original neck parts in filament from [`../stl`](../stl).

The heights include a 5 mm gap under the parts for supports. `single_parts` has every part in its own file, in case you want to reprint one.

## Buy

| Qty | Item | For |
|---|---|---|
| 19 (buy 25) | standard M3 nut, 5.5 mm wide, 2.4 mm thick | everything below |
| 12 | M3 x 8 mm button head screw | chest plate 4, back plate 4, head plate 4 |
| 4 | M3 x 12 mm button head screw | chassis to stand |
| 2 | M3 x 12 mm hex head bolt | phone jaw knobs |
| 1 | M3 x 20 mm hex head bolt | neck knob |
| 1 | 2 mm hex key, L-shaped | button head screws |
| 1 | 1.5 mm self-adhesive rubber or foam sheet, about 10 x 10 cm | phone pads |
| 1 | super glue or epoxy | shoulder frames and covers |
| | paint: black, gunmetal, graphite, amber | lettering and finish |

The phone holder alone needs only the 2 hex head bolts, 2 nuts and the rubber sheet.

## Resin

Use an ABS-like or tough resin. Standard resin is fine for the chest, but the jaws and phone rests can snap in it.

## Slice (Anycubic Photon Workshop)

1. Choose **Photon Mono 4 Ultra** as the machine and open one plate file.
2. Keep the angle. The parts are already tilted so that most support marks land on the hidden sides.
3. Open **Support** and generate automatic supports over the whole part, not only from the build plate. Use medium thickness. Keep the 5 mm gap under the parts. **The files have no supports in them, so do not skip this step.**
4. Delete any support inside the screw holes or the six-sided pockets.
5. Use the settings below, slice, then run the island detector in the preview. Add a support wherever it marks a spot.

| Setting | Value |
|---|---|
| Layer height | 0.05 mm |
| Exposure | 2.6 s |
| Light-off time | 1 s |
| Bottom exposure | 30 s |
| Bottom layers | 5 |
| Lift distance and speed | 5 mm, 8 mm/s |

These are Anycubic's published values for this printer with its Standard, ABS-Like Resin Pro 2, ABS-Like Resin 3.0 and Tough Resin 2.0: https://store.anycubic.com/pages/resin-user-manual. For another brand, use the numbers from its maker.

## After printing

1. Wear nitrile gloves and eye protection, and keep the room ventilated. Uncured resin irritates skin.
2. Wash and dry the parts, remove the supports, then cure them. Follow the times on your resin bottle.
3. Chest: brush black paint into the sunken letters and wipe the surface clean before it dries.

## Put the torso together

Test every joint dry before gluing or painting.

1. **Plate nuts:** from outside, push an M3 x 8 screw through each of the 8 corner holes of the chassis. Inside, thread a nut onto it and tighten gently, so that the nut is pulled into its six-sided pocket. Add a tiny drop of glue beside the nut, let it dry, then take the screw out. You reach the nuts through the large front opening.
2. **Shoulder covers:** glue them in from inside the chassis, with the round disc showing through the side opening. Then glue the shoulder frames on the outside.
3. **Stand:** slide a nut into the side slot of each of the 4 columns. Put the belt on the columns and the chassis on the belt. Fit the 4 M3 x 12 button head screws from inside the chassis.
4. **Neck:** slide a nut into the slot at the back of the neck post. Put the neck into the opening on top of the chassis. Hold the neck clamp against the roof from inside. Put the M3 x 20 bolt through the neck knob, with the head in its pocket, and screw it up through the clamp into the nut. Finger tight.
5. **Chest and back plates:** 4 M3 x 8 screws each.
6. **Head:** slide 4 nuts into the slots at the top of the neck, two from above and one from each side. Screw the head plate on from the phone side with 4 M3 x 8 screws, before the rubber sheet and the phone.

Tighten screws only until they stop. Resin cracks if you force it.

## Put the phone holder together

1. Push one M3 nut into each six-sided pocket on the screen side of the head plate. A tiny drop of glue at the edge holds it. Keep glue off the thread.
2. Put one bolt through each knob, with the bolt head in the six-sided pocket.
3. Slide the jaws between the rails on the back, then screw the knobs through the jaw slots into the nuts.
4. Stick on the sheet:
   - 2 pieces of 10 x 30 mm on the two raised blocks behind the phone
   - 2 pieces of 11 x 11 mm on the phone rests
   - 2 pieces of 12 x 35 mm on the inside of the jaws
   - 2 strips of 4 x 35 mm behind the front lips of the jaws. Leave these out if the phone in its case is thicker than about 9.5 mm.
5. Tighten the knobs by finger only.

It takes phones 64 to 84 mm wide (case included), 130 mm or taller, and up to about 11 mm thick.

**Try it with an old phone over a cushion first.**

With a 250 g phone on top, the finished torso is top-heavy. By calculation, a sideways push of about 100 g at the top of the phone is enough to tip it. Hold the stand down with double-sided tape.

## What changed from the filament version

- Trapped M3 nuts replace the melted-in metal inserts.
- The narrow links that carry the phone rests were 2.2 mm thick. They are now 5.9 mm.
- Jaw sides are 3.0 mm thick, up from 2.4 mm, with a reinforced inner corner and 0.1 mm more play on each side in the rails.
- The separate soft back pads are now raised blocks with rubber sheet on top.
- The chest letters stay sunken and are painted, because the loose letters are too small to handle well.

- The chassis has solid screw posts with trapped nuts.
- One fixed neck replaces the neck yoke, tilt motor and tilt cradle. It looks the same from outside, but the head does not turn or tilt.
- Shoulder covers show the face of the shoulder motors without any motors inside.

Left out on purpose: the electronics tray, which is hidden and only useful with the boards, and the battery door, which belongs to the hips.
