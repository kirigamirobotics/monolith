# CAD source

`monolith.py` builds the robot. It starts from `solid.py`, `models.py` and `plat.py`, and `realparts.py` holds the bought parts. Run everything from this folder.

```
pip install numpy scipy trimesh manifold3d networkx rtree shapely matplotlib pillow
python export2.py monolith                                # print files and print_parts.csv, in export/
python monolith.py monolith monolith_small monolith_big   # collision check with three phone sizes
python pr.py monolith 1                                   # weights and shapes for the physics tests, robot_monolith.json
```

`models.py` uses the DejaVu Sans Bold font at `/usr/share/fonts/truetype/dejavu`, as on most Linux systems. Change the path on other systems.

Other checks: `audit.py` which way each part could come off, `heads.py` and `under.py` screw seats, `access.py` tool access, `headscan.py` 1,620 poses with the screw heads, `cabcheck.py` cables, `fasteners.py` the screw list.

Pictures need `bpy` (Blender as a Python package): `build2.py`, `shots.py`, `expl.py`, `anim2.py` (needs the recorded drive that `physics/rec2.py` in monolith-simulation writes), `board.py`, `wheel.py`, `fixes.py`. These were not run again for this release.

The physics and grip tests are in [monolith-simulation](../../../../../monolith-simulation).
