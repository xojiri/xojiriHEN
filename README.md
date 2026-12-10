<!--
Copyright (C) 2026 xojiri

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
  <img src="docs/assets/logo.png" alt="xojiriHEN" width="190">
</p>

<h1 align="center">xojiriHEN</h1>

<p align="center">
  Homebrew enabler for PS4 and PS5. Native toolbox, instant plugins, cheats, packages.<br>
  One payload, two consoles.
</p>

<p align="center">
  <a href="https://github.com/xojiri/xojiriHEN/releases/latest"><img src="https://img.shields.io/github/v/release/xojiri/xojiriHEN?include_prereleases&style=flat-square&label=version&color=4c8dff" alt="Version"></a>
  <a href="https://github.com/xojiri/xojiriHEN/actions/workflows/build.yml"><img src="https://img.shields.io/github/actions/workflow/status/xojiri/xojiriHEN/build.yml?branch=main&style=flat-square&label=build" alt="Build"></a>
  <img src="https://img.shields.io/badge/PS4-003791?style=flat-square" alt="PS4">
  <img src="https://img.shields.io/badge/PS5-0070d1?style=flat-square" alt="PS5">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-GPLv3%2B-d73a49?style=flat-square" alt="License"></a>
</p>

<p align="center">
  <a href="https://xojiri.github.io/xojiriHEN/">Launch on console</a> ·
  <a href="https://xojiri.github.io/xojiriHEN/about.html">About</a> ·
  <a href="https://github.com/xojiri/xojiriHEN/releases/latest">Downloads</a> ·
  <a href="docs/toolbox.md">Toolbox</a>
</p>

---

## Quick start

| Console | Firmware |
| --- | --- |
| PS4 | 4.74 to 14.04 |
| PS5 | Any with a kernel exploit |

1. Run the exploit for your console and firmware.
2. Load xojiriHEN:
   - **PS4**: load `payload.bin` from your exploit host or a USB drive, or send `xojiriHEN-PS4.elf` to port 9021.
   - **PS5**: send `xojiriHEN-PS5.elf` to port 9021.
3. Open **Settings > ★ xojiriHEN Toolbox**, or the toolbox entry in the quick menu.

From a PC on the same network:

```sh
nc <console-ip> 9021 < xojiriHEN-PS4.elf
```

## Web launcher

<p align="center">
  <img src="docs/assets/launcher.png" alt="The xojiriHEN launcher" width="760">
</p>

Open **[xojiri.github.io/xojiriHEN](https://xojiri.github.io/xojiriHEN/)** in the PS4 browser and press **Start**.
The page runs the kernel exploit for PS4 firmware **11.00 to 14.02** and loads xojiriHEN when it is done.
Nothing is installed on the console; the pages are static files.

Tick **autostart** and the run begins five seconds after the page opens.
The run page shows each step, and says when the console needs a restart.

A failed run costs nothing: reopen the browser and press start again.
If the page says the handles are not defused, do not close the browser; restart the console instead.

## Features

| Area | What you get |
| --- | --- |
| **Toolbox** | Native pages in Settings and the quick menu, with a controller shortcut from anywhere. Close the app, reload ShellUI, restart the HEN. |
| **Plugins** | Games are held at their entry point, plugins load, then the game runs. Per-game plugins from the toolbox, no ini files. |
| **Cheats** | Cheats and master codes for the running game, from the toolbox, the game menu or a shortcut. Three cheat sources. |
| **Packages** | Every package on internal storage and connected drives. One at a time, or a queue. From a URL, a path or a web upload page. |
| **Overlay** | FPS, CPU, memory, temperatures and fan speed over any game, placed and coloured how you like. |
| **PS5** | Home screen folders, folder sort in the library, library search on older firmware. |
| **PS4** | Title IDs under each tile, BIN payloads, a switch to hide PSN tiles. |
| **System** | Fan target, USB access inside games, disc eject, clock sync, Remote Play pairing. |
| **Updates** | Checks for a new release once per boot and installs it from the toolbox. |

## Services

Turn each one on or off in **Configuration > Services**.

| Service | Port | | Service | Port |
| --- | --- | --- | --- | --- |
| ELF Loader | 9021 | | Shell Server | 2323 |
| BIN Loader (**PS4**) | 9090 | | Debug Server | 2159 |
| FTP Server | 2121 | | Discord RPC | 8000 |
| Kernel Log | 3232 | | Web Server | 8080 |

## Files

Everything lives in `/data/xojiriHEN/`:

```
/data/xojiriHEN/
├── config.ini        settings written by the toolbox
├── payloads/         ELF and BIN payloads
├── plugins/          plugin PRX files
├── pkgs/             packages to install
├── logs/             bootstrapper.txt and daemon.txt
└── latest.elf        update kept for the next boot
```

Payloads, plugins and packages are also picked up from `/data/payloads`, `/data/plugins` and the `payloads`, `plugins` and `pkgs` folders on each drive. The full list of keys is in [docs/configuration.md](docs/configuration.md).

## Something went wrong?

- Logs are in `/data/xojiriHEN/logs/`. Take them over FTP.
- For live output, connect a TCP client to port 3232.
- Try **Reload ShellUI** or **Restart Daemon** in **Configuration > Debug** before you reboot.
- Still stuck? [Open an issue](https://github.com/xojiri/xojiriHEN/issues/new/choose) with the logs attached.

## Documentation

| Document | Contents |
| --- | --- |
| [docs/toolbox.md](docs/toolbox.md) | Every toolbox page and option |
| [docs/configuration.md](docs/configuration.md) | Every file and key xojiriHEN keeps |
| [docs/build.md](docs/build.md) | Building from source |
| [docs/index.html](docs/index.html) | The project site |

## License

GNU General Public License v3.0 or later. See [LICENSE](LICENSE) and [REUSE.toml](REUSE.toml).

xojiriHEN is not affiliated with Sony Interactive Entertainment.
