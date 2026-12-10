#!/usr/bin/env python3
# Copyright (C) 2026 xojiri
#
# This program is free software; you can redistribute it and/or modify it
# under the terms of the GNU General Public License as published by the
# Free Software Foundation; either version 3, or (at your option) any
# later version.
#
# This program is distributed in the hope that it will be useful, but
# WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU
# General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program; see the file COPYING. If not, see
# <http://www.gnu.org/licenses/>.

"""Put a jmp in front of the PS4 payload, for the web loader.

The loader maps the file at an address it picks, then starts a thread at the
first byte. payload.bin is the bootstrapper linked with ENTRY(_start) and its
_start is the first byte of .text, so the entry is offset 0 of the file -- a
jmp of +0 from the end of the five byte instruction lands exactly there. The
displacement is NOT taken from the ELF header: that value is the entry of the
compressed bootstrapper ELF, which is a different image, and jumping to it
lands inside the packed data.

Usage:
    python3 tools/make_web_payload.py payload.bin xojiriHEN-PS4.elf out.bin

The ELF argument is kept for the callers that pass it; it is not read.
"""

import sys


def main():
    if len(sys.argv) != 4:
        print(__doc__.strip())
        return 2

    flat_path, _elf_path, out_path = sys.argv[1:]

    with open(flat_path, "rb") as handle:
        flat = handle.read()

    if not flat:
        raise SystemExit("%s is empty" % flat_path)

    if flat[0] == 0xE9:
        with open(out_path, "wb") as handle:
            handle.write(flat)
        print("%s already starts with a jmp" % flat_path)
        return 0

    # jmp +0: the next instruction is the first byte of the real payload.
    jump = b"\xE9\x00\x00\x00\x00"

    with open(out_path, "wb") as handle:
        handle.write(jump + flat)

    print("wrote %s: jmp +5, %d bytes" % (out_path, len(jump) + len(flat)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
