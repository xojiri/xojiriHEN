<!--
Copyright (C) 2026 xojiri
Copyright (C) 2026 ItsJokerZz

This program is free software; you can redistribute it and/or modify it
under the terms of the GNU General Public License as published by the
Free Software Foundation; either version 3, or (at your option) any
later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program; see the file COPYING. If not, see
<http://www.gnu.org/licenses/>.
-->

<p align="center">
  <img src="docs/assets/logo.png" alt="xojiriHEN logo" width="180">
</p>

<h1 align="center">xojiriHEN</h1>

<p align="center">
  One homebrew enabler for PS4 and PS5: a native toolbox, instant plugins and everything else you need, on both consoles.
</p>

<p align="center">
  <a href="https://github.com/xojiri/xojiriHEN/releases/latest"><img src="https://img.shields.io/github/v/release/xojiri/xojiriHEN?include_prereleases&style=flat-square&label=version&color=4c8dff" alt="Latest version"></a>
  <a href="https://github.com/xojiri/xojiriHEN/releases"><img src="https://img.shields.io/github/downloads/xojiri/xojiriHEN/total?style=flat-square&label=downloads&color=2ea44f" alt="Downloads"></a>
  <a href="https://github.com/xojiri/xojiriHEN/actions/workflows/build.yml"><img src="https://img.shields.io/github/actions/workflow/status/xojiri/xojiriHEN/build.yml?branch=main&style=flat-square&label=build" alt="Build status"></a>
  <img src="https://img.shields.io/badge/PS4-003791?style=flat-square" alt="PS4">
  <img src="https://img.shields.io/badge/PS5-0070d1?style=flat-square" alt="PS5">
  <a href="LICENSE"><img src="https://img.shields.io/badge/GPLv3%2B-d73a49?style=flat-square" alt="License: GPLv3+"></a>
</p>

---

## Contents

- [Launch on your console](#launch-on-your-console)
- [Getting started](#getting-started)
- [Why xojiriHEN](#why-xojirhen)
- [Features](#features)
  - [Toolbox](#toolbox)
  - [Home screen and library](#home-screen-and-library)
  - [Game overlay](#game-overlay)
  - [Payloads and plugins](#payloads-and-plugins)
  - [Cheats](#cheats)
  - [Package installer](#package-installer)
  - [Services](#services)
  - [System tools](#system-tools)
- [Something went wrong?](#something-went-wrong)
- [Documentation](#documentation)
- [Credits](#credits)
- [License](#license)

## Launch on your console

The project site has a page for this: **[xojiri.github.io/xojiriHEN/launch](https://xojiri.github.io/xojiriHEN/launch.html)**

It shows the payload for your console and the exact command to send it from a PC, ready to copy. Open it in the console browser and it names the console and firmware it finds.

## Getting started

| Console | Firmware |
| --- | --- |
| PS4 | 4.74 to 14.04 |
| PS5 | Any with a kernel exploit |

Core HEN features such as fake PKG support rely on kstuff on both consoles.

1. Run the exploit for your console and firmware.
2. Load xojiriHEN:
   - **PS4**: load `payload.bin` from your exploit host or USB, or send `xojiriHEN-PS4.elf` to an ELF loader on port 9021.
   - **PS5**: send `xojiriHEN-PS5.elf` to an ELF loader on port 9021.
3. Open **Settings > ★ xojiriHEN Toolbox**, or the toolbox entry in the quick menu.

From a PC on the same network, an ELF loader takes the file straight off your disk:

```sh
nc <console-ip> 9021 < xojiriHEN-PS4.elf
```

Put payloads, plugins and packages in `/data/xojiriHEN/payloads`, `plugins` and `pkgs` over FTP, or [anywhere else xojiriHEN looks](docs/configuration.md#where-xojirhen-looks-for-files).

## Why xojiriHEN

- **One HEN for PS4 and PS5.** The same toolbox, settings and features on both consoles, built from one codebase.
- **Plugins load instantly.** When a game starts, xojiriHEN holds it at its entry point, loads its plugins, then lets it go. Plugins are in place before the game runs any of its own code.
- **Per-game plugins from the toolbox.** Pick a game, press a plugin, done. No ini files to edit.
- **Folders on the PS5 home screen**, something the system never had.
- **No reboots to recover.** Reload ShellUI or restart xojiriHEN from the toolbox, and it comes back by itself after rest mode.

## Features

Everything works on both consoles unless it is marked **PS4** or **PS5**.

### Toolbox

- Native pages in the system Settings and the quick menu, reachable from anywhere with a controller shortcut.
- Close the running app, reload ShellUI or restart xojiriHEN without rebooting.
- The console's own Debug Settings and Debug Menu.
- Built-in updater. It checks for a new release once per boot and lets you know when one is out, ready to download from the toolbox.

### Home screen and library

- Title IDs on each game tile.
- Console Info Overlay on the home screen: model, serial number, operation mode and more.
- A game's options menu gains **★ xojiriHEN Cheats**, **★ Delete Update** and **Go to Game Hub**.
- **PS5**: home folders, a **Folder Default** sort and library search on firmware without a native one.
- **PS4**: an option to hide PSN tiles on the home screen.

### Game overlay

- Frame rate, CPU, memory, temperatures, fan speed and more, drawn over any game.
- Placed, sized, coloured and ordered how you like.

### Payloads and plugins

- Start or stop any payload, or load it at startup in the order you choose.
- ELF payloads on both consoles; **PS4**: BIN payloads too.
- Load or unload plugins in the running game, and autoload them per title.

### Cheats

- Cheats and master codes for the running game, from the toolbox, a game's options menu or a shortcut.
- Cheat sources: etaHEN, GoldHEN and OnionHEN.

### Package installer

- Finds packages on internal storage and every connected drive.
- Install one, or queue several and install them all.
- Install from a URL, a path on the console or a web upload page.

### Services

Turn each one on or off in **Configuration > Services**.

| Service | Port |
| --- | --- |
| ELF Loader (elfldr) | 9021 |
| BIN Loader (binldr), **PS4** | 9090 |
| FTP Server (ftpsrv) | 2121 |
| Kernel Log Server (klogsrv) | 3232 |
| Web Server (websrv) | 8080 |
| Shell Server (shsrv) | 2323 |
| Debug Server (gdbsrv) | 2159 |
| Discord RPC Server (rpcsrv) | 8000 |

### System tools

- Fan target.
- USB and external drives inside apps and games.
- Close the disc player or eject the disc xojiriHEN was loaded from.
- Clock sync and Remote Play pairing.

## Something went wrong?

- Logs are in `/data/xojiriHEN/logs/` (`bootstrapper.txt` and `daemon.txt`); grab them over FTP.
- For live output, connect any TCP client or klog viewer to port 3232 on the console.
- Try **Reload ShellUI** or **Restart Daemon** in **Configuration > Debug** before rebooting.
- Still stuck? [Open a bug report](https://github.com/xojiri/xojiriHEN/issues/new/choose) with the logs attached.

## Documentation

| Document | What is in it |
| --- | --- |
| [docs/toolbox.md](docs/toolbox.md) | Every toolbox page and option |
| [docs/configuration.md](docs/configuration.md) | Defaults, and every file xojiriHEN keeps with its keys and format |
| [docs/build.md](docs/build.md) | Building xojiriHEN from source |
| [docs/index.html](docs/index.html) | The project site, published to GitHub Pages |

## Credits

xojiriHEN is put together by [xojiri](https://github.com/xojiri).

It builds on the engine written by [ItsJokerZz](https://github.com/ItsJokerZz) and on the PlayStation homebrew scene. Their work is kept under the GPL, with the copyright notices they wrote.

### Thanks to

LightningMods, John Törnblom, EchoStretch, Specter, Sleirsgoevy, earthonion, OSM (Master Odin), SiSTRo, Flatz, qwertyoruiopz, fail0verflow, Kiwidog, ChendoChap, Drakmor, Buzzer-re, Znullptr, Al-Azif, BestPig, Sonic-Iso, zecoxao, SocraticBliss, Biorn1950, idc, Joonie, Vortex, red_prig, Kernel Panic, TheMagịcalBlob, Niels Lohmann, Lee Thomason, kokke, Lasse Collin, Igor Pavlov, Tsuda Kageyu, Michael Maltsev, Andrey Unis, Vyacheslav Patkov, illusionyy, Bucanero.

And the testers: ArabPixel, kalaposfos, zReal, Grum, GOTAY, RaringM, Nobody64, Optus.

### Built on

| Project | Used for |
| --- | --- |
| [etaHEN](https://github.com/etaHEN/etaHEN) and its forks, [PS4-HEN](https://github.com/Scene-Collective/ps4-hen), [Orbis Toolbox](https://github.com/OSM-Made/Orbis-Toolbox) | Reference for the HEN, toolbox and ShellUI work |
| [PS4](https://github.com/ps4-payload-dev/sdk) and [PS5](https://github.com/ps5-payload-dev/sdk) Payload SDKs, [OpenOrbis](https://github.com/OpenOrbis/OpenOrbis-PS4-Toolchain), [StubMaker](https://github.com/OSM-Made/StubMaker) | Toolchains and library stubs |
| [elfldr](https://github.com/ps-payload-dev/elfldr), [NineS](https://github.com/ps-payload-dev/NineS), kstuff ([kstuff-ng](https://github.com/EchoStretch/kstuff-ng)) | Loading payloads, injection and kernel patches |
| [MinHook](https://github.com/TsudaKageyu/minhook), [nlohmann/json](https://github.com/nlohmann/json), [TinyXML-2](https://github.com/leethomason/tinyxml2), [tiny-AES-c](https://github.com/kokke/tiny-AES-c), [XZ Embedded](https://github.com/tukaani-project/xz-embedded) | Hooks, JSON, XML, AES and compression |
| [psdevwiki.com](https://www.psdevwiki.com) | Documentation |

## License

GNU General Public License v3.0 or later; see [LICENSE](LICENSE) and [REUSE.toml](REUSE.toml).

xojiriHEN is not affiliated with Sony Interactive Entertainment.
