![Kirigami Robotics: a body you can print, a brain you already carry](docs/images/banner.png)

# Monolith

Monolith is a half-metre humanoid that you print at home. It rolls on powered wheels in its feet, moves its head, arms and hands, and uses your phone as its face and brain. By Kirigami Robotics.

> The pictures on this page and in the guides are computer-made renders. Bought parts vary, so expect to measure, file and adjust a little. [STATUS.md](STATUS.md) lists the computer checks and what to measure on your own parts.

<img src="docs/images/monolith_hero.png" width="420" alt="Render of Monolith standing, with a phone as its head">

| | |
|---|---|
| Height, weight | 521 mm, about 2.3 kg with a phone |
| Printed parts | 71, about 1 kg of PLA and TPU, on a 220 x 220 mm bed |
| Motors | 12 serial bus servos |
| Controller | Seeed XIAO ESP32-S3, Bluetooth LE |
| Phone | Android or iPhone, 64 to 84 mm wide with its case |
| Parts cost | about US$430 plus a few small parts, without phone, shipping and tax |

**It can** roll at up to 0.33 m/s, turn, wave, look around, talk, and hold light things up to 100 g.
**It cannot** walk, climb, pick things up from the floor, or see the edge of a table.

## Build one

1. Read [SAFETY.md](SAFETY.md). There is a lithium battery and there are motors that can pinch.
2. Read [docs/FIRST_BUILD.md](docs/FIRST_BUILD.md). It tells you what to buy, print and check first, so that a mistake costs you one part and not the whole robot.
3. Buy the parts in [hardware/bom.csv](hardware/bom.csv) and [hardware/screws.csv](hardware/screws.csv).
4. Print the files in [hardware/stl](hardware/stl) with the settings in [hardware/README.md](hardware/README.md).
5. Put it together with [docs/ASSEMBLY.md](docs/ASSEMBLY.md).
6. Download [monolith-firmware](../../../monolith-firmware) and open its `monolith-setup.html` in Chrome or Edge on a computer. It loads the program onto the ESP32 and teaches the robot its own body.
7. Install the app, see [monolith-app](../../../monolith-app).

**Want to try it without a robot?** The [app](../../../monolith-app) has a virtual robot, and [monolith-simulation](../../../monolith-simulation) shows the robot with real physics in your browser.

## What is in here

| Folder | What it is |
|---|---|
| [docs](docs) | design, assembly guide, step-by-step build plan |
| [hardware](hardware) | print files, parts lists, Blender files, CAD source, and a display-only torso for resin printers |

## The Monolith repositories

| Repository | What it is |
|---|---|
| **monolith** (this one) | start here: print files, parts lists, assembly guide, design, safety |
| [monolith-app](../../../monolith-app) | the phone app and its small AI server |
| [monolith-firmware](../../../monolith-firmware) | the ESP32 program and the setup page |
| [monolith-simulation](../../../monolith-simulation) | physics tests, and the robot in your browser |

## The AI

The app talks through a small server that you run yourself, with your own Anthropic API key, which costs money per message. The key is never in the app. When you turn on See, one front camera picture goes to the AI with each thing you say. The AI can only choose from a fixed list of actions, and it may not use the wheels until you allow it.

## License

Scripts are under Apache 2.0. Print files, CAD and documents are under CC BY-SA 4.0. The names and logos are not included. See [LICENSING.md](LICENSING.md) and [THIRD_PARTY.md](THIRD_PARTY.md).
