# Stone 77 proof bench: the two-machine harness.
# tools/pixels.py drives ONE machine through its
# monitor socket; this stone's bench is two QEMU
# instances joined by the emulator's socket road,
# so the harness is generalised here to drive two
# machines — each with its own monitor socket, its
# own screendump, its own typing — in the same
# shapes pixels.py keeps: the monitor's greeting
# and prompt, `sendkey` typing, `screendump`
# pictures parsed as PPM, and the terminal's kept
# answers DECODED letter by letter against the
# system's own letter shapes (parsed from
# src/font.nifla, the house way).
#
# A Machine is one running instance. The scenarios
# (stone77-boot1.py, stone77-boot2.py) hold two and
# speak to each in turn.

import re
import socket
import sys
import time

BLUE = (0, 0, 170)
LIGHT = (170, 170, 170)

_vals = {}
for _m in re.finditer(r"block\[(\d+)\] = (\d+)",
                      open("src/font.nifla").read()):
    _vals[int(_m.group(1))] = int(_m.group(2))
GLYPHS = {}
for _code in range(32, 127):
    GLYPHS[_code] = tuple(_vals.get((_code - 32) * 8 + _r, 0)
                          for _r in range(8))

_failures = []


def expect(cond, why):
    if cond:
        print(f"ok: {why}")
    else:
        print(f"NOT OK: {why}")
        _failures.append(why)
    return cond


class Machine:
    def __init__(self, sock_path, dump_path, name):
        self.name = name
        self.dump_path = dump_path
        deadline = time.time() + 15
        self.sock = None
        while time.time() < deadline:
            try:
                self.sock = socket.socket(socket.AF_UNIX,
                                          socket.SOCK_STREAM)
                self.sock.connect(sock_path)
                break
            except OSError:
                if self.sock is not None:
                    self.sock.close()
                self.sock = None
                time.sleep(0.2)
        if self.sock is None:
            raise IOError(f"{name}: the QEMU monitor never opened")
        self.sock.settimeout(5)
        self._buf = b""
        self._until_prompt()

    def _until_prompt(self):
        while b"(qemu)" not in self._buf:
            chunk = self.sock.recv(4096)
            if not chunk:
                raise IOError(f"{self.name}: the monitor closed")
            self._buf += chunk
        out, self._buf = self._buf.decode(errors="replace"), b""
        return out

    def command(self, text):
        self.sock.sendall(text.encode() + b"\n")
        return self._until_prompt()

    def dump(self):
        self.command(f"screendump {self.dump_path}")
        time.sleep(0.15)
        try:
            with open(self.dump_path, "rb") as f:
                data = f.read()
        except OSError:
            return None
        parts = []
        i = 0
        while len(parts) < 4:
            while i < len(data) and data[i:i + 1].isspace():
                i += 1
            if data[i:i + 1] == b"#":
                while data[i:i + 1] != b"\n":
                    i += 1
                continue
            j = i
            while j < len(data) and not data[j:j + 1].isspace():
                j += 1
            parts.append(data[i:j])
            i = j
        i += 1
        if parts[0] != b"P6":
            return None
        return (int(parts[1]), int(parts[2]), data[i:])

    def pixel(self, d, x, y):
        w, h, px = d
        o = (y * w + x) * 3
        return (px[o], px[o + 1], px[o + 2])

    def count(self, d, rgb):
        w, h, px = d
        n = 0
        for o in range(0, len(px) - 2, 3):
            if px[o] == rgb[0] and px[o + 1] == rgb[1] \
                    and px[o + 2] == rgb[2]:
                n += 1
        return n

    def sendkey(self, name):
        self.command(f"sendkey {name}")
        time.sleep(0.25)

    def typewrite(self, text):
        for ch in text:
            if "a" <= ch <= "z":
                self.sendkey(ch)
            elif ch == " ":
                self.sendkey("spc")
            elif "0" <= ch <= "9":
                self.sendkey(ch)
            else:
                raise ValueError(f"typewrite cannot type {ch!r}")

    def enter(self):
        self.sendkey("ret")

    def quit(self):
        try:
            self.command("quit")
            self.sock.close()
        except Exception:
            pass


def cell_bitmap(m, d, cx, cy, ink):
    rows = []
    for r in range(8):
        v = 0
        for c in range(8):
            if m.pixel(d, cx + 2 * c + 1, cy + 2 * r + 1) == ink:
                v |= 1 << (7 - c)
        rows.append(v)
    return tuple(rows)


def decode(m, d, prow, pcol, text, ink):
    out = []
    for i in range(len(text)):
        bm = cell_bitmap(m, d, (pcol + i) * 16, prow * 16, ink)
        if all(v == 0 for v in bm):
            out.append(" ")
            continue
        best, bestd = None, 999
        for code, g in GLYPHS.items():
            dist = sum(bin(a ^ b).count("1") for a, b in zip(bm, g))
            if dist < bestd:
                bestd, best = dist, code
        out.append(chr(best) if bestd <= 2 else "?")
    return "".join(out)


def row_text(m, d, row, width=56):
    return decode(m, d, row, 7, " " * width, LIGHT).rstrip()


def find_line(m, text, tries=40):
    """The terminal's kept answers stand at rows 33
    to 43, two cells in from the terminal window's
    left at cell 5 — scan them all for the line read
    exactly, over fresh dumps. A telling longer
    than the window's usable width (48 cells) is
    wrapped by the terminal at a space, so a line
    is also sought as one row joined to the next
    by the space it wrapped at."""
    for _ in range(tries):
        d = m.dump()
        if d is None or d[0] != 1024:
            time.sleep(0.5)
            continue
        for row in range(33, 44):
            if decode(m, d, row, 7, text, LIGHT) == text:
                return text
            if row < 43:
                joined = row_text(m, d, row) + " " \
                    + row_text(m, d, row + 1)
                if joined == text:
                    return text
        time.sleep(0.5)
    return None


def wait_desktop(m, secs=60):
    """Poll one machine's screen until its desktop
    stands (the 1024-wide face of light, its blue
    counted). Gives back the dump, or None."""
    end = time.time() + secs
    while time.time() < end:
        try:
            d = m.dump()
        except (IOError, OSError):
            d = None
        if d is not None and d[0] == 1024 and m.count(d, BLUE) > 5000:
            return d
        time.sleep(0.4)
    return None


def wedged(m):
    d = m.dump()
    return d is not None and d[0] == 720


def verdict(machines):
    for m in machines:
        m.quit()
    if _failures:
        print(f"FAIL ({len(_failures)} check(s) failed)")
        sys.exit(1)
    print("PASS")
    sys.exit(0)
