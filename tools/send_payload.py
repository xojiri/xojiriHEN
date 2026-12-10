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

"""Send an ELF payload to the xojiriHEN ELF loader (port 9021).

Usage:
    python3 tools/send_payload.py <console-ip> xojiriHEN-PS4.elf

The loader takes the raw ELF and nothing else, so the file goes out as is.
"""

import socket
import sys
import time

PORT = 9021


def main():
    if len(sys.argv) != 3:
        print(__doc__.strip())
        return 2

    host, path = sys.argv[1], sys.argv[2]

    with open(path, "rb") as handle:
        data = handle.read()

    if len(data) < 4 or data[:4] != b"\x7fELF":
        print("%s is not an ELF file" % path)
        return 1

    with socket.create_connection((host, PORT), timeout=10) as sock:
        sock.sendall(data)
        try:
            sock.shutdown(socket.SHUT_WR)
        except OSError:
            pass
        time.sleep(0.2)

    print("sent %d bytes to %s:%d" % (len(data), host, PORT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
