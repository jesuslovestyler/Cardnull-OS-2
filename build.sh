#!/bin/sh
# Builds Cardnull OS 2.
#
#   build/cardnull.elf — the system itself: a bare-metal Nifla
#                        program that boots on its own.
#   build/welcome.feather — the welcome feather (built only when
#                        its source is present, from Stone 5 on),
#                        compiled WITH its card by the compiler's
#                        feather mode (Nifla Stone 20, adopted
#                        here November 15, 2026).
#   build/paint.feather — the paint feather (Stone 24), built
#                        the same way, riding the disc as its
#                        own module beside the welcome feather's.
#   build/calculator.feather — the calculator feather
#                        (Stone 30), built the same way again,
#                        riding as its own module beside them.
#   build/face.feather — the face feather (Stone 64),
#                        built the same way again, riding
#                        as its own module beside them.
#   build/pictures.feather — the pictures feather
#                        (Stone 104), built the same way
#                        again, riding in the eighth
#                        berth (Stone 103) beside them.
#   build/tunes.feather — the tunes feather
#                        (Stone 105), built the same way
#                        again, riding in the ninth
#                        berth (Stone 103) beside them.
#
# Every feather is sealed the moment it is built
# (Stone 66): tools/seal-feather.py writes the card's
# maker: line and the seal — since Stone 95 written
# under the word signature: — so a shipped feather
# carries its maker's seal and the door can reckon it.
#
# And signed the moment after it is sealed (Stone 74):
# tools/sign-feather.py writes the card's signature:
# line — the maker's true Ed25519 signature, made with
# a private key that never stands in this repository
# (see tools/make-maker-key.py). If no maker's key
# stands in its keeping place, the signing fails and
# this build fails with it: since Stone 74 the door
# counts a card without its signature line as damaged,
# so a build that cannot sign must not ship feathers.
#
# The compiler is Nifla's own `niflac`; it stays in the Nifla
# repository and is never copied into this one. NIFLA_REPO names
# the Nifla checkout (default ~/workspace/nifla-repo); if its
# niflac has not been built yet, it is built first.

set -e
cd "$(dirname "$0")"

NIFLA_REPO="${NIFLA_REPO:-$HOME/workspace/nifla-repo}"
if [ ! -x "$NIFLA_REPO/niflac" ]; then
    (cd "$NIFLA_REPO" && ./build.sh >/dev/null)
fi

mkdir -p build

# The kernel is several files, never one big one: the main
# body (src/cardnull.nifla) holds the boot sequence and all
# the system's state, and the libraries join it as preludes
# — files of pure functions laid under the body, as if they
# stood at its top. Each is named here, in the order they
# are laid:
#   screenlib  the screen library (Stone 3)
#   clock      the clock's face and the time choice
#   bootmods   reading what the loader brought (Stones 4–5)
#   featherdoor  the feather door (Stone 5)
#   commands   deciding what a typed word is answered with
#   usbkey     ears on the USB road (Stone 6)
#   xhcikey    ears on the modern USB road (Stone 32)
#   rtclock    the real clock: the CMOS reading and the
#              calendar reckoning (Stone 7)
#   diskkeep   what the system remembers on a hard disk
#              (Stone 8)
#   font       the letters of the face of light: the
#              hand-drawn bitmap font (Stone 9)
#   pixface    the face of light: the picture screen's
#              desk, its palette, and its drawing (Stone 9)
#   mouse      the pointer: the PS/2 mouse's waking and
#              its packets (Stone 13)
#   speaker    the voice: the PC speaker's notes, timed
#              off the timer's count (Stone 18)
#   rest       the resting: the ACPI power doors, the
#              reset doors, and the final halt (Stone 25)
#   verses     the kept set of verses the verse window
#              shows, and the day's reckoning (Stone 29)
#   helpwords  the plain words the help window shows,
#              in sixteen short pages (Stones 31, 53,
#              100, and 106)
#   bibletext  the book of Jonah, whole, in the World
#              English Bible's wording, as the Bible
#              reading window shows it (Stone 41)
#   usbstick   the USB stick in the running system:
#              a mass-storage device raised on the xHCI
#              bus, its sectors read and written by the
#              bulk-only transport, and the keeping's
#              layout kept on it (Stone 43)
#   twoscreen  the second screen: a second display
#              adapter found on the PCI bus and raised
#              through the Bochs video extension in its
#              MMIO ground, carrying a still companion
#              page (Stone 44)
#   netcard    the network card: an Intel 82540
#              found on the PCI bus, woken, its link
#              and its own address read (Stone 65),
#              its rings and the first packet when a
#              keeper asks (Stone 68), and the first
#              carriage carried and answered
#              (Stone 69)
LIBRARIES="src/screenlib.nifla src/clock.nifla src/bootmods.nifla src/featherdoor.nifla src/commands.nifla src/usbkey.nifla src/xhcikey.nifla src/rtclock.nifla src/diskkeep.nifla src/font.nifla src/pixface.nifla src/mouse.nifla src/speaker.nifla src/rest.nifla src/verses.nifla src/helpwords.nifla src/bibletext.nifla src/usbstick.nifla src/twoscreen.nifla src/netcard.nifla"
PRELUDE=""
for lib in $LIBRARIES; do
    # Word splitting is intended: one --prelude pair per file.
    PRELUDE="$PRELUDE --prelude $lib"
done

# The shipped kernel asks the loader for a picture screen
# (Stone 9): 1024x768, thirty-two bits a pixel. The same
# kernel is also built once without the asking, as
# cardnull-text.elf — the disc laid down with it proves
# the text face's honest fallback (prove-stone9.sh).
# shellcheck disable=SC2086
"$NIFLA_REPO/niflac" --bare --video 1024x768x32 src/cardnull.nifla $PRELUDE -o build/cardnull.elf
# shellcheck disable=SC2086
"$NIFLA_REPO/niflac" --bare src/cardnull.nifla $PRELUDE -o build/cardnull-text.elf

if [ -f src/welcome-feather.nifla ]; then
    # The feather is built WITHOUT the screen-library prelude:
    # as the language stands, a feather's floor blocks must be
    # handed plainly-shaped values where they are handed, and
    # the library's parameterized floor tools are refused in a
    # feather build even when uncalled. The feather carries its
    # own drawing code. (See src/welcome-feather.nifla.)
    "$NIFLA_REPO/niflac" --bare --guest --feather src/welcome-feather.nifla -o build/welcome.feather
    python3 tools/seal-feather.py build/welcome.feather
    python3 tools/sign-feather.py build/welcome.feather
    echo "Built build/welcome.feather (the welcome feather, with its card)"
    # The paint feather (Stone 24): a second feather, built
    # the same way — its own source, its own card, laid on
    # the disc as its own module (paint.fea) and received
    # through the same door.
    "$NIFLA_REPO/niflac" --bare --guest --feather src/paint-feather.nifla -o build/paint.feather
    python3 tools/seal-feather.py build/paint.feather
    python3 tools/sign-feather.py build/paint.feather
    echo "Built build/paint.feather (the paint feather, with its card)"
    # The calculator feather (Stone 30): a third feather,
    # built the same way — its own source, its own card,
    # laid on the disc as its own module (calc.fea) and
    # received through the same door.
    "$NIFLA_REPO/niflac" --bare --guest --feather src/calculator-feather.nifla -o build/calculator.feather
    python3 tools/seal-feather.py build/calculator.feather
    python3 tools/sign-feather.py build/calculator.feather
    echo "Built build/calculator.feather (the calculator feather, with its card)"
    # The face feather (Stone 64): a fourth feather, built
    # the same way — its own source, its own card, laid on
    # the disc as its own module (face.fea) and received
    # through the same door.
    "$NIFLA_REPO/niflac" --bare --guest --feather src/face-feather.nifla -o build/face.feather
    python3 tools/seal-feather.py build/face.feather
    python3 tools/sign-feather.py build/face.feather
    echo "Built build/face.feather (the face feather, with its card)"
    # The Chirpy feather (Stone 85): a fifth feather,
    # the first browser, built the same way — its own
    # card at its head, sealed and signed the moment
    # it is built, as its sisters are.
    "$NIFLA_REPO/niflac" --bare --guest --feather src/chirpy-feather.nifla -o build/chirpy.feather
    python3 tools/seal-feather.py build/chirpy.feather
    python3 tools/sign-feather.py build/chirpy.feather
    echo "Built build/chirpy.feather (the Chirpy feather, with its card)"
    # The pictures feather (Stone 104): a sixth feather,
    # which looks at the one kept picture, built the
    # same way — its own source, its own card, laid on
    # the disc in the eighth berth (pictures.fea) and
    # received through the same door.
    "$NIFLA_REPO/niflac" --bare --guest --feather src/pictures-feather.nifla -o build/pictures.feather
    python3 tools/seal-feather.py build/pictures.feather
    python3 tools/sign-feather.py build/pictures.feather
    echo "Built build/pictures.feather (the pictures feather, with its card)"
    # The tunes feather (Stone 105): a seventh feather,
    # which holds the hymns' names and the pick and asks
    # the house to sing, built the same way — its own
    # source, its own card, laid on the disc in the ninth
    # berth (tunes.fea) and received through the same door.
    "$NIFLA_REPO/niflac" --bare --guest --feather src/tunes-feather.nifla -o build/tunes.feather
    python3 tools/seal-feather.py build/tunes.feather
    python3 tools/sign-feather.py build/tunes.feather
    echo "Built build/tunes.feather (the tunes feather, with its card)"
    # The one small module that still rides beside it on the
    # disc: the settings (Stone 4). The feather's card is no
    # longer a module of its own — it stands at the feather's
    # head, laid there by the compiler (Nifla Stone 20).
    python3 tools/make-modules.py build/settings.bin
fi

echo "Built build/cardnull.elf (Cardnull OS 2)"
