# Stone 70 proof, boot 1: the card fitted, the
# bench peer answering, and the Quiet Network's
# guard told. The bench is Stone 69's: an e1000
# with the address 52:54:00:12:34:57 on the
# emulator's socket road, the scenario itself the
# peer, answering from 52 55 0A 00 02 02. The word
# 'carry' is typed FIRST and told as come back
# whole; then the word 'net' is typed and its
# whole answer DECODED letter by letter against
# the system's own letter shapes (parsed here
# from src/font.nifla, the house way): Stone 65's
# three lines, Stone 68's two, and this stone's
# four — the guard in plain words (nothing
# listens; it speaks only when asked) and the
# wire's reckonings since the rising, reading 3
# sent and 3 heard: the carriage's asking, the
# carriage itself, and this asking, each sent
# and each answered — the reckonings standing
# where the keeper can read them, counting the
# whole rising and not just the word that asks.
# The order is chosen with care: the two answers
# together fill the terminal's kept region
# exactly (eleven lines), for a pre-existing
# fault of the terminal — control-proved on the
# Stone 67 tree during this stone's proving,
# where the word 'time' alone shows it — stops
# the terminal answering further words once the
# region has scrolled; that fault is recorded in
# this stone's README section as a gap for a
# future stone, and this proof asserts nothing
# past the scroll. The peer's own readings are
# asserted as at Stone 69.
#
# A boot the bench's SeaBIOS wedged (its screen
# still the 720x400 text mode) is no verdict on
# the stone: this scenario says so and leaves by
# exit 2, and prove-stone70.sh relaunches it. Any
# other failure is a failure.

import re
import socket
import sys
import threading

BLUE = (0, 0, 170)
LIGHT = (170, 170, 170)

PEER_MAC = bytes([0x52, 0x55, 0x0A, 0x00, 0x02, 0x02])
GUEST_MAC = bytes([0x52, 0x54, 0x00, 0x12, 0x34, 0x57])
PEER_NUM = bytes([10, 0, 2, 2])
GUEST_NUM = bytes([10, 0, 2, 15])
WORDS = b"The first carriage."

state = {"arp_ok": False, "udp_ok": False,
         "udp_detail": "the carriage never reached the peer",
         "stop": False}


def ipcheck(hdr):
    s = 0
    for i in range(0, 20, 2):
        s += (hdr[i] << 8) + hdr[i + 1]
    while s > 0xFFFF:
        s = (s & 0xFFFF) + (s >> 16)
    return s == 0xFFFF


def ipcheck_build(hdr):
    s = 0
    for i in range(0, 20, 2):
        s += (hdr[i] << 8) + hdr[i + 1]
    while s > 0xFFFF:
        s = (s & 0xFFFF) + (s >> 16)
    return 0xFFFF - s


def peer():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    # The emulator's socket road listens on the bench
    # port; this end connects to it. On that road
    # every frame travels with a four-byte count of
    # its length before it, in the wire's big-endian
    # order — the road's own framing, read and
    # written exactly.
    for _ in range(40):
        try:
            sock.connect(("127.0.0.1", 10099))
            break
        except OSError:
            time.sleep(0.5)
    sock.settimeout(0.5)
    buf = b""

    def frames():
        nonlocal buf
        while True:
            while len(buf) < 4:
                chunk = sock.recv(4096)
                if not chunk:
                    return
                buf += chunk
            n = int.from_bytes(buf[:4], "big")
            while len(buf) < 4 + n:
                chunk = sock.recv(4096)
                if not chunk:
                    return
                buf += chunk
            frame = buf[4:4 + n]
            buf = buf[4 + n:]
            yield frame

    def send(frame):
        sock.sendall(len(frame).to_bytes(4, "big") + frame)

    while not state["stop"]:
        try:
            for data in frames():
                if len(data) < 14:
                    continue
                etype = (data[12] << 8) + data[13]
                if etype == 0x0806 and len(data) >= 42:
                    oper = (data[20] << 8) + data[21]
                    if oper == 1 and data[38:42] == PEER_NUM:
                        if data[6:12] == GUEST_MAC and data[28:32] == GUEST_NUM:
                            state["arp_ok"] = True
                        reply = GUEST_MAC + PEER_MAC + bytes([8, 6])
                        reply += bytes([0, 1, 8, 0, 6, 4, 0, 2])
                        reply += PEER_MAC + PEER_NUM + GUEST_MAC + GUEST_NUM
                        reply += bytes(18)
                        send(reply)
                elif etype == 0x0800 and len(data) >= 42:
                    ip = data[14:34]
                    if ip[9] != 17:
                        continue
                    if ip[12:16] != GUEST_NUM or ip[16:20] != PEER_NUM:
                        state["udp_detail"] = ("the carriage's number heading "
                                               "names the wrong sender or receiver")
                        continue
                    if not ipcheck(ip):
                        state["udp_detail"] = ("the carriage's number reckoning "
                                               "does not hold")
                        continue
                    udp = data[34:42]
                    sport = (udp[0] << 8) + udp[1]
                    dport = (udp[2] << 8) + udp[3]
                    ulen = (udp[4] << 8) + udp[5]
                    payload = data[42:34 + ulen]
                    if dport != 7 or sport != 4000:
                        state["udp_detail"] = (f"the carriage's doors are {sport} "
                                               f"to {dport}, not 4000 to 7")
                        continue
                    if payload != WORDS:
                        state["udp_detail"] = f"the carriage's words read {payload!r}"
                        continue
                    state["udp_ok"] = True
                    state["udp_detail"] = "the carriage reached the peer whole"
                    rlen = 20 + 8 + len(payload)
                    rip = bytearray(20)
                    rip[0] = 69
                    rip[2] = (rlen >> 8) & 0xFF
                    rip[3] = rlen & 0xFF
                    rip[5] = 2
                    rip[8] = 64
                    rip[9] = 17
                    rip[12:16] = PEER_NUM
                    rip[16:20] = GUEST_NUM
                    ck = ipcheck_build(bytes(rip))
                    rip[10] = (ck >> 8) & 0xFF
                    rip[11] = ck & 0xFF
                    rudp = bytes([0, 7, (4000 >> 8) & 0xFF, 4000 & 0xFF,
                                  0, 8 + len(payload), 0, 0])
                    frame = GUEST_MAC + PEER_MAC + bytes([8, 0]) + bytes(rip) \
                        + rudp + payload
                    send(frame)
            return
        except socket.timeout:
            continue
        except OSError:
            break
    sock.close()


threading.Thread(target=peer, daemon=True).start()

_vals = {}
for _m in re.finditer(r"block\[(\d+)\] = (\d+)",
                      open("src/font.nifla").read()):
    _vals[int(_m.group(1))] = int(_m.group(2))
GLYPHS = {}
for _code in range(32, 127):
    GLYPHS[_code] = tuple(_vals.get((_code - 32) * 8 + _r, 0)
                          for _r in range(8))


def cell_bitmap(d, cx, cy, ink):
    rows = []
    for r in range(8):
        v = 0
        for c in range(8):
            if pixel(d, cx + 2 * c + 1, cy + 2 * r + 1) == ink:
                v |= 1 << (7 - c)
        rows.append(v)
    return tuple(rows)


def decode(d, prow, pcol, text, ink):
    out = []
    for i in range(len(text)):
        bm = cell_bitmap(d, (pcol + i) * 16, prow * 16, ink)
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


def find_line(text):
    """The terminal's kept answers stand at rows 33
    to 43, two cells in from the terminal window's
    left at cell 5 — scan them all for the line read
    exactly, over a few fresh dumps."""
    for _ in range(16):
        d = dump()
        if d is None or d[0] != 1024:
            time.sleep(0.5)
            continue
        for row in range(33, 44):
            if decode(d, row, 7, text, LIGHT) == text:
                return text
        time.sleep(0.5)
    return None


d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 5000, 40)
if d is None:
    d = dump()
    if d is not None and d[0] == 720:
        print("WEDGED: SeaBIOS left the boot in its text mode")
        sys.exit(2)
expect(d is not None, "the desktop is drawn, with a network card fitted")
if d:
    typewrite("carry")
    enter()
    said = find_line("A carriage went out, and it came back.")
    expect(said == "A carriage went out, and it came back.",
           f"the carriage is told as come back (read: {said!r})")
    said = find_line("Its words came back whole.")
    expect(said == "Its words came back whole.",
           f"the carriage's words are told as whole (read: {said!r})")
    typewrite("net")
    enter()
    said = find_line("An Intel 82540 network card is here.")
    expect(said == "An Intel 82540 network card is here.",
           f"the card is named in plain words (read: {said!r})")
    said = find_line("Its address is 52 54 00 12 34 57.")
    expect(said == "Its address is 52 54 00 12 34 57.",
           f"the card's own address reads as the six groups the bench set (read: {said!r})")
    said = find_line("Its link stands up.")
    expect(said == "Its link stands up.",
           f"the link is told as standing up (read: {said!r})")
    said = find_line("It called out on the wire, and was answered.")
    expect(said == "It called out on the wire, and was answered.",
           f"the asking is told as answered by the peer (read: {said!r})")
    said = find_line("The answer came from 52 55 0A 00 02 02.")
    expect(said == "The answer came from 52 55 0A 00 02 02.",
           f"the answerer's address reads as the peer's six groups (read: {said!r})")
    said = find_line("Nothing listens unless you ask it to.")
    expect(said == "Nothing listens unless you ask it to.",
           f"the guard is told: nothing listens unless the keeper asks (read: {said!r})")
    said = find_line("It speaks only when you ask it to.")
    expect(said == "It speaks only when you ask it to.",
           f"the guard is told: it speaks only when asked (read: {said!r})")
    said = find_line("Packets sent since the rising: 3.")
    expect(said == "Packets sent since the rising: 3.",
           f"the sent reckoning reads 3: the carriage's asking, the carriage, and this asking (read: {said!r})")
    said = find_line("Packets heard since the rising: 3.")
    expect(said == "Packets heard since the rising: 3.",
           f"the heard reckoning reads 3: the three answers (read: {said!r})")
    expect(state["arp_ok"],
           "the peer received the system's asking, well-formed")
    expect(state["udp_ok"],
           f"the peer received the carriage whole ({state['udp_detail']})")

state["stop"] = True
done()
