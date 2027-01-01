# Contributing

The most useful help right now is a **build report**. Open an issue and say which stage of [docs/FIRST_BUILD.md](docs/FIRST_BUILD.md) you reached, what you measured, and what went wrong. Photos help.

For changes:

- `docs/DESIGN.md` is the source of truth. Change it first, then the app, the ESP32 program and the CAD.
- Change print files through `hardware/source`, not by hand.
- Changes to the app, the ESP32 program or the simulation go to their own repositories: [monolith-app](../../../monolith-app), [monolith-firmware](../../../monolith-firmware), [monolith-simulation](../../../monolith-simulation). The tests there compare their limits with `docs/DESIGN.md`.
- By contributing, you agree that your work is published under the licenses in [LICENSING.md](LICENSING.md).

Never commit API keys, access codes or signing keys.
