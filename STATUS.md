# Checks and limits

## Computer checks

| What | How | Result |
|---|---|---|
| Print files | every file tested for holes, size and loose pieces | 71 of 71 closed and within a 220 x 220 mm bed |
| Print files match the CAD | rebuilt from `hardware/source` and compared | 71 of 71 match |
| Parts do not collide | neutral pose with three phone sizes, and 1,620 arm and head poses | no contact |
| Screws | 168 placed in the model, each with a hole and room for a tool | 14 heads on sloped faces touch on one edge first, by up to about 0.5 mm. The rest sit flat |
| Standing, driving, stopping, slopes, bumps, pushes | physics simulation | results in [docs/DESIGN.md](docs/DESIGN.md), section 9, and the tests in [monolith-simulation](../../../monolith-simulation). It got stuck where a 5° ramp starts abruptly |
| [ESP32 program](../../../monolith-firmware) | the real control code driven by the real app code, with twelve pretend motors | tests pass |
| ESP32 program | built from this source with ESP-IDF 6.1.1 | builds |
| [App](../../../monolith-app) | limits, messages, stopping, motions, AI answers, Bluetooth code with a stand-in robot | tests pass |
| Android app | built from this source | builds |

## Measure on your own parts

Bought parts vary, and some makers leave details out. [docs/FIRST_BUILD.md](docs/FIRST_BUILD.md) says when to do each check.

| What | Why it matters |
|---|---|
| The omni wheel's width | the feet assume 26 mm. The seller does not list it |
| The SC09 hand motor's ears, shaft position and plug | the palms use typical values |
| ST3215 and SC09 motors on one data line | the maker does not say outright that both types can share a line |
| The servo adapter's signal level and its 12 V supply on a servo socket | not documented by the maker |
| 5264 plugs and thin servo leads carrying three motors in a row | check that they do not get warm |
| Snap and press fits | they depend on your printer |

## Limits

- Slopes up to 3°, and at most 100 g in each hand.
- The driving results come from a simulation on a hard floor. They do not cover carpet or uneven floors.
- Battery life of 45 to 90 minutes is a calculated value.
- The iPhone app comes as source only. Building it needs a Mac, see [monolith-app](../../../monolith-app).

If you find something, please open an issue with the result, good or bad.
