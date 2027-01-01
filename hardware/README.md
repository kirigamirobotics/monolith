# Hardware

| File | What it is |
|---|---|
| `stl/` | 71 print files, already turned to the suggested side |
| `print_parts.csv` | size, weight, material and supports for each part |
| `bom.csv` | everything to buy |
| `screws.csv` | every screw, place by place |
| `monolith.blend`, `monolith_sim_animation.blend` | 3D model and simulated drive, for Blender. They show design v3.4, which looks the same as v3.5 |
| `source/` | the CAD, in Python, with the collision checks |
| `display-torso-resin/` | a display-only torso and phone holder for the Anycubic Photon Mono 4 Ultra. It has no motors |

## Print settings

| Parts | Material | Settings |
|---|---|---|
| shoulder, arm, forearm and head brackets | PLA, or PETG, which is tougher | 0.2 mm layers, 5 walls, 40% infill |
| all other hard parts | PLA | 0.2 mm layers, 3 walls, 20% infill |
| tyres, heel rollers, joint caps, pads | TPU 95A | |

`print_parts.csv` says which parts need supports. Print one of each pair first and test the fit. Files that end in `_L` and `_R` are mirror images, apart from `back_pad` and `rest_pad`, which are the same.

`brand_chest` and `brand_back` are the loose letters for the plates. Print them in a second colour, or leave them out and use a sticker.

**The name and logo:** you may build a robot with the lettering for yourself. Leave it off robots and kits that you sell or publish as your own design, see [LICENSING.md](../LICENSING.md).
