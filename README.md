<p align="center"><img src="android/images/logo.svg" alt="Tundra logo" width="128"></p>

# Tundra

Tundra is a fork of [Polar](https://github.com/hidayat077/Polar), itself a fork of [Banana Native](https://github.com/moceure/BananaNative), based on [nxnative](https://github.com/seedds/nxnative). It adds upstream nxnative's whole game library: every nxnative game profile that Polar's Android host can take, checked and kept in step by one script.

It runs Switch and Switch 2 games on Android phones from your own console dumps. Like Wine, it does not emulate hardware: the game's ARM64 code runs natively on the phone's CPU while Tundra handles Horizon OS system services and translates NVN graphics to Vulkan (with ahead-of-time shader translation to SPIR-V).

> [!NOTE]
> Unofficial and experimental. This repository contains no Nintendo code, firmware, or keys, and does not decrypt anything. Use only dumps of games you own.

## Games imported from nxnative

Tundra adds upstream [nxnative](https://github.com/seedds/nxnative)'s game library to Polar's. The [import report](docs/nxnative_import.md) lists every imported game with its status, and the [games table](dm/games/README.md#games) links each one's note. A profile holds no game code, only the game's settings and patches: you still prepare each game from your own dump.

Imported games are **bring-up**: none has been played on Android yet, and the app warns before starting one. They are not in the default APK, which compiles a host for every game it carries. To get an APK with the games you own:

1. On GitHub, open **Actions** → **build-apk** → **Run workflow**.
2. In **games**, enter their title IDs, separated by commas (the import report has them).
3. Download the APK from the run's artifacts.

Games that cannot run on this host yet (32-bit games, and a few whose patches use rules this host cannot apply) are kept in `dm/games-pending` with the reason, and the build names it if you ask for one.

To refresh the library from nxnative: `python3 scripts/sync_nxnative.py` (`--help` for its options).

> [!WARNING]
> Unverified on device / CI build pending: the imported games and the games input of the build have not been run on a phone or in CI yet.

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
