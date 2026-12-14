<p align="center"><img src="android/images/logo.svg" alt="Tundra logo" width="128"></p>

# Tundra

Tundra is a fork of [Polar](https://github.com/hidayat077/Polar), itself a fork of [Banana Native](https://github.com/moceure/BananaNative), based on [nxnative](https://github.com/seedds/nxnative). It adds upstream nxnative's whole game library: every nxnative game profile that Polar's Android host can take, checked and kept in step by one script.

It runs Switch and Switch 2 games on Android phones from your own console dumps. Like Wine, it does not emulate hardware: the game's ARM64 code runs natively on the phone's CPU while Tundra handles Horizon OS system services and translates NVN graphics to Vulkan (with ahead-of-time shader translation to SPIR-V).

> [!NOTE]
> Unofficial and experimental. This repository contains no Nintendo code, firmware, or keys, and does not decrypt anything. Use only dumps of games you own.

## Game library

`dm/games` holds 665 game profiles: Polar's 300 and 365 imported from nxnative (20 of those use settings this host ignores, flagged for review). A profile carries no game code, only the game's constants and patches; you still pack each game from your own dump. The list, with each game's status, is in [docs/nxnative_import.md](docs/nxnative_import.md).

Imported games have passed every check against this host but have not been played on Android yet. Treat them as untested, and report what works.

To bring in new nxnative games:

```
python3 scripts/sync_nxnative.py              # fetch upstream nxnative and import
python3 scripts/sync_nxnative.py --dry-run    # only write the report
```

The script imports only profiles that load cleanly in this host's rewriter. It holds back the ones that would not run (32-bit games, and patches in rule formats this rewriter cannot apply yet) in `dm/games-pending`, with the reason. It never changes Polar's own Android-tuned profiles unless you pass `--update-shared`. Run `python3 scripts/sync_nxnative.py --help` for all options.

## Requirements

- Android 13+ phone with a Snapdragon (Adreno) GPU; Android 12/12L works with the experimental Android 12 build
- Your own game dump (`base/`, `updates/<version>/`, `dlc/`, or a `.nup` package)

## Setup

1. Install the Android APK (package name `dev.polar.android`, kept from Polar so installs and saves carry over) and grant **All files access**.
2. Prepare a game pack on PC/Mac (`scripts/polar.bat` or `scripts/polar.command`) or directly on the phone via **Add game** → **Prepare**.
3. Launch the game from the app.

## Licence and credits

- Android build & internals: [android/README.md](android/README.md)
- Player guides: [docs/guides/getting-started.md](docs/guides/getting-started.md) · [docs/guides/troubleshooting.md](docs/guides/troubleshooting.md)
- Built on [Banana Native](https://github.com/moceure/BananaNative) and [nxnative](https://github.com/seedds/nxnative) by seedds (MIT). The Android app is **GPL-3.0-or-later** as a whole ([android/NOTICE.md](android/NOTICE.md)).
