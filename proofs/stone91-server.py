# Stone 91 proof: the far page server, serving
# LINKED pages. This program is NOT this
# system: it is a bench program standing at the
# wire's other end, at the road's near-end
# number, 10.0.2.2, with the card address the
# emulator's own peer has used since Stone 68
# (52 55 0A 00 02 02). It speaks the page road's
# words exactly as they stand on the wire:
#
#   - it answers the wire's address-asking for
#     its number with its card address;
#   - it HEARS the page-ask broadcast (the
#     neighbour's road) and never answers it —
#     its log says so, so the proof can tell the
#     two roads apart;
#   - it answers a page-ask ADDRESSED to it —
#     the far ask, Stone 89's road — with the
#     page itself: "PAGE:", the name, a newline,
#     and the page's three lines, from its own
#     shelf below, which is not the system's
#     shelf: 'river' stands here and on no
#     Cardnull shelf.
#
# In its silent way (the word 'silent' in place
# of 'serve') it hears everything and answers
# nothing, not even the address-asking.
#
# Every hearing and answering is written to the
# log file it is handed, one line each, so the
# proof script can reckon the road the page
# truly rode.
#
# Usage: python3 proofs/stone91-server.py
#   <port> <serve|silent> <logfile>

import socket
import sys
import time

PORT = int(sys.argv[1])
MODE = sys.argv[2]
LOG = open(sys.argv[3], "a", buffering=1)

SERVER_MAC = bytes([0x52, 0x55, 0x0A, 0x00, 0x02, 0x02])
SERVER_NUM = bytes([10, 0, 2, 2])
BCAST_MAC = bytes([0xFF] * 6)

PAGES = {
    # Stone 91's pages carry links by the one
    # link rule: a bracketed name in the text.
    # 'river' links onward to 'mill' and 'ford';
    # 'mill' links back to 'river'; 'ford' is a
    # page with no links at all.
    "river": ("# The River Page",
              "The river runs down to the mill pond.",
              "Walk on to the [mill] to see the wheel,",
              "or rest by the [ford] a while."),
    "mill": ("# The Mill Page",
             "The great wheel turns all day,",
             "grinding corn for the village.",
             "Back to the [river] you go."),
    "ford": ("# The Ford Page",
             "Flat stones cross the shallow water.",
             "Mind your step on the wet rock."),
}


def page_payload(name):
    if name in PAGES:
        lines = PAGES[name]
    else:
        lines = ("This shelf holds no page",
                 "by that name. Ask for",
                 "'river' to read one.")
    return ("PAGE:" + name + "\n" + "\n".join(lines)).encode()


def ipcheck_build(hdr):
    s = 0
    for i in range(0, 20, 2):
        s += (hdr[i] << 8) + hdr[i + 1]
    while s > 0xFFFF:
        s = (s & 0xFFFF) + (s >> 16)
    return 0xFFFF - s


def main():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    for _ in range(60):
        try:
            sock.connect(("127.0.0.1", PORT))
            break
        except OSError:
            time.sleep(0.5)
    else:
        LOG.write("server-failed: the wire never opened\n")
        return
    sock.settimeout(0.5)
    LOG.write("server-up mode=%s\n" % MODE)
    buf = b""
    ipid = [100]

    def send(frame):
        sock.sendall(len(frame).to_bytes(4, "big") + frame)

    while True:
        try:
            chunk = sock.recv(4096)
            if not chunk:
                return
            buf += chunk
        except socket.timeout:
            continue
        except OSError:
            return
        while len(buf) >= 4:
            n = int.from_bytes(buf[:4], "big")
            if len(buf) < 4 + n:
                break
            frame = buf[4:4 + n]
            buf = buf[4 + n:]
            if len(frame) < 14:
                continue
            dst_mac = frame[0:6]
            src_mac = frame[6:12]
            etype = (frame[12] << 8) + frame[13]
            if etype == 0x0806 and len(frame) >= 42:
                oper = (frame[20] << 8) + frame[21]
                if oper == 1 and frame[38:42] == SERVER_NUM:
                    if MODE == "serve":
                        reply = src_mac + SERVER_MAC + bytes([8, 6])
                        reply += bytes([0, 1, 8, 0, 6, 4, 0, 2])
                        reply += SERVER_MAC + SERVER_NUM
                        reply += src_mac + frame[28:32]
                        reply += bytes(18)
                        send(reply)
                        LOG.write("arp-answered\n")
                    else:
                        LOG.write("arp-heard-silent\n")
                continue
            if etype != 0x0800 or len(frame) < 42:
                continue
            ip = frame[14:34]
            if ip[9] != 17:
                continue
            udp = frame[34:42]
            dport = (udp[2] << 8) + udp[3]
            ulen = (udp[4] << 8) + udp[5]
            payload = frame[42:34 + ulen]
            if dport != 4000 or not payload.startswith(b"page:"):
                continue
            name = payload[5:].decode("ascii", "replace")
            if dst_mac == BCAST_MAC or ip[16:20] == bytes([10, 0, 2, 255]):
                LOG.write("broadcast-ask-heard name=%s (not answered)\n"
                          % name)
                continue
            if dst_mac == SERVER_MAC and ip[16:20] == SERVER_NUM:
                LOG.write("far-ask name=%s\n" % name)
                if MODE != "serve":
                    LOG.write("far-ask-unanswered mode=%s\n" % MODE)
                    continue
                body = page_payload(name)
                total = 20 + 8 + len(body)
                rip = bytearray(20)
                rip[0] = 69
                rip[2] = (total >> 8) & 0xFF
                rip[3] = total & 0xFF
                ipid[0] += 1
                rip[4] = (ipid[0] >> 8) & 0xFF
                rip[5] = ipid[0] & 0xFF
                rip[8] = 64
                rip[9] = 17
                rip[12:16] = SERVER_NUM
                rip[16:20] = ip[12:16]
                ck = ipcheck_build(bytes(rip))
                rip[10] = (ck >> 8) & 0xFF
                rip[11] = ck & 0xFF
                rudp = bytes([0x0F, 0xA0, 0x0F, 0xA0,
                              ((8 + len(body)) >> 8) & 0xFF,
                              (8 + len(body)) & 0xFF, 0, 0])
                send(src_mac + SERVER_MAC + bytes([8, 0])
                     + bytes(rip) + rudp + body)
                LOG.write("page-sent name=%s\n" % name)


main()
