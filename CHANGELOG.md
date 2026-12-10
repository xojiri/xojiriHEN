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

# Changelog

Every release of xojiriHEN, newest first. Changes apply to both consoles unless marked **PS4** or **PS5**.

Releases before v2.00 belong to the engine this project started from; their notes are in the upstream repository.

## v2.00

The project is new: new name, new look, new build outputs and a site to launch it from.

### Name and look

- Every part of the system is called xojiriHEN now: the toolbox pages, the settings, the updater, the logs, the release files and the version string.
- New logo, a black cat with blue eyes, used by the toolbox, the icons and the project site.
- Data moved to `/data/xojiriHEN/`. On a console that still has `/data/xojiriHEN` from an older setup, move `config.ini`, `payloads`, `plugins` and `pkgs` there once.

### Build

- Release files are `xojiriHEN-PS4.elf`, `xojiriHEN-PS5.elf` and `payload.bin`.
- Internal names follow the new brand: `XOJIRIHEN_*` build flags, `xojirihen_*` element ids and a new icon pack header.
- The build starts again from build 1 on both consoles.

### Site

- New project site in `docs/`, published to GitHub Pages: home page, and a launch page that names the console you open it on and gives the command to send the payload from a PC.

## v1.05

Last release under the previous name.
