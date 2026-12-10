#!/usr/bin/env python3
# Copyright (C) 2026 xojiri
#
# This program is free software; you can redistribute it and/or modify it
# under the terms of the GNU General Public License as published by the
# Free Software Foundation; either version 3, or (at your option) any
# later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program; see the file COPYING. If not, see
# <http://www.gnu.org/licenses/>.

"""Put a jmp in front of the PS4 payload, for the web loader.

The loader maps the file at an address it picks, then starts a thread at the
first byte. The payload is position independent, but its entry point is not
at offset 0, so the file has to begin with a jump to it.

Usage:
    python3 tools/make_web_payload.py payload.bin xojiriHEN-PS4.elf out.bin
"""

import struct
import sys


def entry_offset(elf_path):
    with open(elf_path, "rb") as handle:
        header = handle.read(64)

    if header[:4] != b"\x7fELF" or header[4] != 2:
        raise SystemExit("%s is not a 64-bit ELF" % elf_path)

    return struct.unpack_from("<Q", header, 0x18)[0]


def main():
    if len(sys.argv) != 4:
        print(__doc__.strip())
        return 2

    flat_path, elf_path, out_path = sys.argv[1:]

    with open(flat_path, "rb") as handle:
        flat = handle.read()

    if not flat:
        raise SystemExit("%s is empty" % flat_path)

    if flat[0] == 0xE9:
        with open(out_path, "wb") as handle:
            handle.write(flat)
        print("%s already starts with a jmp" % flat_path)
        return 0

    entry = entry_offset(elf_path)
    target = entry + 5
    jump = b"\xE9" + struct.pack("<i", target - 5)

    with open(out_path, "wb") as handle:
        handle.write(jump + flat)

    print("wrote %s: jmp +0x%x, %d bytes" % (out_path, target, len(jump) + len(flat)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
