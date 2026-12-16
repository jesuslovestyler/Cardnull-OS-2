#!/bin/sh
# Builds the Cardnull OS 2 witness disc: dist/cardnull-os-2.iso.
#
# The disc carries everything, and nothing else is needed:
#
#   /boot/cardnull.elf    the system itself
#   /boot/settings.bin    the settings module (Stone 4)
#   /boot/feather.fea     the welcome feather (Stone 5),
#                         carrying its card at its own head
#                         (Nifla Stone 20)
#   /boot/paint.fea       the paint feather (Stone 24),
#                         its own module with its own card,
#                         received through the same door
#   /boot/calc.fea        the calculator feather (Stone 30),
#                         its own module with its own card,
#                         received through the same door
#   /boot/face.fea        the face feather (Stone 64),
#                         its own module with its own card,
#                         received through the same door
#   /boot/pictures.fea    the pictures feather
#                         (Stone 104), its own module
#                         with its own card, riding in
#                         the eighth berth Stone 103
#                         laid, received through the
#                         same door
#   /boot/tunes.fea       the tunes feather
#                         (Stone 105), its own module
#                         with its own card, riding in
#                         the ninth berth Stone 103
#                         laid, received through the
#                         same door
#   /boot/boot.img        the BIOS boot image: Cardnull's
#                         own bootloader (Stone 11 —
#                         boot/cardnull-boot.asm)
#   /boot/efi.img         the EFI system partition image:
#                         \EFI\BOOT\BOOTX64.EFI — Cardnull's
#                         own EFI loader (Stone 16 —
#                         boot/cardnull-efi.c) — and its own
#                         copies of the kernel and modules
#
# The disc boots BOTH ways (the EFI door was healed by
# Stone 9 — see the README): on a BIOS machine through the
# El Torito boot image, and on a UEFI machine through the
# EFI system partition. At BOTH doors stands Cardnull's
# OWN loader now: at the BIOS door since Stone 11 (written
# for this repository, in assembly, public domain), and at
# the EFI door since Stone 16 (boot/cardnull-efi.c, a
# freestanding C program compiled for the firmware's own
# calling way and linked as an EFI application). Each
# reads the system and its modules, sets the picture mode
# the system asks for, lays the multiboot information in
# the same shape, and hands over — no GRUB stands at
# either door any more. The disc is laid with xorriso's
# El Torito support for both entries. (The bench's
# grub-mkrescue was tried first, long ago, and, from its
# relocated tree, silently produced a disc with no boot
# image at all; the explicit route below is the one that
# is proven — see prove-iso.sh.)
#
# The EFI loader's building: clang (a system clang when
# present, else the bench's own tree at ~/qemu-root)
# compiles the loader's C and its handover assembly for
# the Windows x64 calling way the UEFI world speaks, the
# system linker lays them as a PE file of the console
# kind, and a two-byte patch — the PE subsystem field,
# set by a small python3 pass below, because the linker
# will not name the EFI kind — makes it an EFI
# application, the kind the firmware loads. The spike of
# this road stands behind Stone 16's README section.
#
# The EFI partition is formed with mtools at its own
# default reckoning for a small image (which lays down
# FAT12): forcing FAT32 at this size was measured on the
# bench to make a partition the firmware would not boot.
#
# Tooling: xorriso and mtools from the PATH; the
# assembler and linker from the system.
#
# Overrides (used by prove-iso.sh to lay variant discs):
#   ISO_OUT, KERNEL_FILE, SETTINGS_FILE, FEATHER_FILE,
#   PAINT_FILE, CALC_FILE, FACE_FILE
#   PICTURES_FILE (Stone 104: the pictures feather's
#   file, riding by default; a variant disc may lay
#   another file — or none — into the berth instead)
#   TUNES_FILE (Stone 105: the tunes feather's
#   file, riding by default; a variant disc may lay
#   another file — or none — into the berth instead)

set -e
cd "$(dirname "$0")"

./build.sh >/dev/null

ISO_OUT="${ISO_OUT:-dist/cardnull-os-2.iso}"
KERNEL_FILE="${KERNEL_FILE:-build/cardnull.elf}"
SETTINGS_FILE="${SETTINGS_FILE:-build/settings.bin}"
FEATHER_FILE="${FEATHER_FILE:-build/welcome.feather}"
PAINT_FILE="${PAINT_FILE:-build/paint.feather}"
CALC_FILE="${CALC_FILE:-build/calculator.feather}"
FACE_FILE="${FACE_FILE:-build/face.feather}"
DESKPIC_FILE="${DESKPIC_FILE:-deskpic.bin}"
CHIRPY_FILE="${CHIRPY_FILE:-build/chirpy.feather}"
PICTURES_FILE="${PICTURES_FILE:-build/pictures.feather}"
TUNES_FILE="${TUNES_FILE:-build/tunes.feather}"

# The stage check (Stone 41): the BIOS doorman stages the
# system file at 0x20000 (Stone 43's laying; Stone 81:
# only as far as the copy loop carries home — the
# loadable end reckoned from the file's program
# headers, sector-rounded as the staging rounds it),
# the five modules on the low ground below it, and
# works in protected mode on a stack whose top stands
# at 0x1F000 (boot/cardnull-boot.asm's own map tells
# the laying).
# Stone 41's growth
# carried the staged file's span across the old stages
# and the old stack silently — the file outgrew the
# header's claim while the claim went on being believed
# — and the running machine reset on a pointer press.
# So the laying is checked here, on every build, by the
# files' ACTUAL sizes and never any claim: the staged
# system span must meet no module stage and not the
# stack's top, every module's stage span must meet
# neither the system span nor another stage, and every
# module file must fit its stage. Stone 43 added the
# segment's own wall to the law: the staged segment's
# end — measured from the file's own program headers,
# never a claim — must stay below 0xA0000, where the
# firmware's reserved ground begins; the segment's
# tail was lost into that ground when its span crossed
# the line from the old stage at 0x40000, and the stage
# stands at 0x20000 now, with the stack's top tucked at
# 0x1F000 between the module stages and it. Stone 81
# added the staged span's own wall: while the file was
# still staged entire, the span ran past 0xA0000 and on
# to 0xCAAA8, overwriting the firmware's shadowed
# picture code on the q35 laying, and the desktop never
# rose — the check watched the segment's end but never
# the span's. Stone 84 took the wall down: the doorman
# stages the system in windows of 32 KiB and carries
# each up the bounce to its high home at 0x400000, so
# the span that stands in low memory is the window
# alone, and the law this check holds is the high
# home's — the loadable end, carried up, must stand
# within the block move's 24-bit reach.
# A build that breaks the law stops here and says so.
SYS_BASE=131072        # 0x20000
STACK_TOP=126976       # 0x1F000
SET_BASE=65536;  SET_SPAN=2048    # 0x10000, 2 KiB
FEA_BASE=67584;  FEA_SPAN=6144    # 0x10800, 6 KiB
PNT_BASE=73728;  PNT_SPAN=8192    # 0x12000, 8 KiB
CAL_BASE=81920;  CAL_SPAN=16384   # 0x14000, 16 KiB
FAC_BASE=98304;  FAC_SPAN=8192    # 0x18000, 8 KiB (Stone 64: the free
                                  # ground above the calculator's
                                  # stage, below the stack's top)
CHR_BASE=106496; CHR_SPAN=20480   # 0x1A000, 20 KiB (Stone 85: the free
                                  # ground above the face feather's
                                  # stage, ending at the stack's top)
SYS_SIZE=$(wc -c < "$KERNEL_FILE")
stage_fail() {
    echo "FAIL: the doorman's stage laying is broken — $1" >&2
    echo "The system file stands at $SYS_SIZE bytes; the staging window at 0x20000 runs to ${SYS_END:-unknown}." >&2
    echo "Move the stages in boot/cardnull-boot.asm and this check together, as the map there tells." >&2
    exit 1
}
# The loadable end, measured from the file's program
# headers — each PT_LOAD's offset plus its file size,
# the greatest of them. Stone 43 held this end below
# the firmware's reserved ground, for the copy loop
# carried it home from the stage; Stone 84 holds it
# against the high home instead, for the bounce
# carries it there now.
PHOFF=$(od -An -tu4 -j 28 -N 4 "$KERNEL_FILE" | tr -d ' ')
PHENT=$(od -An -tu2 -j 42 -N 2 "$KERNEL_FILE" | tr -d ' ')
PHNUM=$(od -An -tu2 -j 44 -N 2 "$KERNEL_FILE" | tr -d ' ')
SEG_TAIL=0
_i=0
while [ "$_i" -lt "$PHNUM" ]; do
    _ph=$(( PHOFF + _i * PHENT ))
    _ptype=$(od -An -tu4 -j "$_ph" -N 4 "$KERNEL_FILE" | tr -d ' ')
    if [ "$_ptype" = "1" ]; then
        _poff=$(od -An -tu4 -j $(( _ph + 4 )) -N 4 "$KERNEL_FILE" | tr -d ' ')
        _pfsz=$(od -An -tu4 -j $(( _ph + 16 )) -N 4 "$KERNEL_FILE" | tr -d ' ')
        _pend=$(( _poff + _pfsz ))
        if [ "$_pend" -gt "$SEG_TAIL" ]; then
            SEG_TAIL=$_pend
        fi
    fi
    _i=$(( _i + 1 ))
done
# The span that stands in low memory (Stone 84): one
# staging window of 32 KiB at 0x20000, through which
# the system's windows and the picture's windows pass
# on their way up the bounce. The checks below hold
# that window against the stages and the stack, as
# they held the old span.
SYS_END=$(( SYS_BASE + 32768 ))
# The high home's law (Stone 84): the loadable end,
# carried up to 0x400000, must stand within the
# firmware block move's reach — its addresses are 24
# bits, so no home and length together may pass
# 0x1000000.
SEG_END=$(( 4194304 + SEG_TAIL ))
if [ "$SEG_END" -gt 16777216 ]; then
    stage_fail "the system's loadable end, carried to its high home, runs to $SEG_END — past the block move's reach (0x1000000)"
fi
# The stack's top must stand outside the system span.
if [ "$STACK_TOP" -ge "$SYS_BASE" ] && [ "$STACK_TOP" -lt "$SYS_END" ]; then
    stage_fail "the protected-mode stack's top (0x1F000) stands inside the staged system's span"
fi
# Each stage: its file fits it, and its span meets neither
# the system span nor (checked pairwise below) another's.
check_stage() {
    _name="$1"; _base="$2"; _span="$3"; _file="$4"
    _size=$(wc -c < "$_file")
    if [ "$_size" -gt "$_span" ]; then
        stage_fail "the $_name file ($_size bytes) outgrows its stage ($_span bytes)"
    fi
    _end=$(( _base + _span ))
    if [ "$_base" -lt "$SYS_END" ] && [ "$SYS_BASE" -lt "$_end" ]; then
        stage_fail "the $_name stage stands inside the staged system's span"
    fi
}
check_stage "settings"        "$SET_BASE" "$SET_SPAN" "$SETTINGS_FILE"
check_stage "feather"         "$FEA_BASE" "$FEA_SPAN" "$FEATHER_FILE"
check_stage "paint feather"   "$PNT_BASE" "$PNT_SPAN" "$PAINT_FILE"
check_stage "calculator feather" "$CAL_BASE" "$CAL_SPAN" "$CALC_FILE"
check_stage "face feather"    "$FAC_BASE" "$FAC_SPAN" "$FACE_FILE"
check_stage "chirpy feather"  "$CHR_BASE" "$CHR_SPAN" "$CHIRPY_FILE"
# The stages among themselves.
stages_meet() {
    _ab="$1"; _ae=$(( $1 + $2 )); _bb="$3"; _be=$(( $3 + $4 ))
    [ "$_ab" -lt "$_be" ] && [ "$_bb" -lt "$_ae" ]
}
if stages_meet "$SET_BASE" "$SET_SPAN" "$FEA_BASE" "$FEA_SPAN" ||
   stages_meet "$SET_BASE" "$SET_SPAN" "$PNT_BASE" "$PNT_SPAN" ||
   stages_meet "$SET_BASE" "$SET_SPAN" "$CAL_BASE" "$CAL_SPAN" ||
   stages_meet "$FEA_BASE" "$FEA_SPAN" "$PNT_BASE" "$PNT_SPAN" ||
   stages_meet "$FEA_BASE" "$FEA_SPAN" "$CAL_BASE" "$CAL_SPAN" ||
   stages_meet "$PNT_BASE" "$PNT_SPAN" "$CAL_BASE" "$CAL_SPAN" ||
   stages_meet "$SET_BASE" "$SET_SPAN" "$FAC_BASE" "$FAC_SPAN" ||
   stages_meet "$FEA_BASE" "$FEA_SPAN" "$FAC_BASE" "$FAC_SPAN" ||
   stages_meet "$PNT_BASE" "$PNT_SPAN" "$FAC_BASE" "$FAC_SPAN" ||
   stages_meet "$CAL_BASE" "$CAL_SPAN" "$FAC_BASE" "$FAC_SPAN" ||
   stages_meet "$SET_BASE" "$SET_SPAN" "$CHR_BASE" "$CHR_SPAN" ||
   stages_meet "$FEA_BASE" "$FEA_SPAN" "$CHR_BASE" "$CHR_SPAN" ||
   stages_meet "$PNT_BASE" "$PNT_SPAN" "$CHR_BASE" "$CHR_SPAN" ||
   stages_meet "$CAL_BASE" "$CAL_SPAN" "$CHR_BASE" "$CHR_SPAN" ||
   stages_meet "$FAC_BASE" "$FAC_SPAN" "$CHR_BASE" "$CHR_SPAN"; then
    stage_fail "two module stages stand inside one another's ground"
fi

# The desktop picture's law (Stone 84): the picture is
# staged in windows through the system's stage and
# carried up by the firmware's block move to its home
# at 0x340000, so it has no low stage to check — its
# law is at the high end: its home must stand clear of
# the modules' row at 0x300000 (the five modules' true
# sizes, laid in a row) and its end must stand inside
# the block move's 24-bit reach (0x1000000).
PIC_SIZE=$(wc -c < "$DESKPIC_FILE")
# Stone 103: the row's reckoning takes the two berths'
# files too, when a variant disc lays them — a berth
# filled past the picture's home is refused here, on
# the ground, exactly as a sister's growth would be.
PICF_SIZE=0
if [ -n "$PICTURES_FILE" ]; then
    PICF_SIZE=$(wc -c < "$PICTURES_FILE")
fi
TUNF_SIZE=0
if [ -n "$TUNES_FILE" ]; then
    TUNF_SIZE=$(wc -c < "$TUNES_FILE")
fi
MODS_END=$(( 3145728 + $(wc -c < "$SETTINGS_FILE") + $(wc -c < "$FEATHER_FILE") + $(wc -c < "$PAINT_FILE") + $(wc -c < "$CALC_FILE") + $(wc -c < "$FACE_FILE") + $(wc -c < "$CHIRPY_FILE") + PICF_SIZE + TUNF_SIZE ))
if [ "$MODS_END" -gt 3407872 ]; then
    stage_fail "the modules' row (ending $MODS_END) meets the desktop picture's home at 0x340000"
fi
if [ $(( 3407872 + PIC_SIZE )) -gt 16777216 ]; then
    stage_fail "the desktop picture ($PIC_SIZE bytes) outgrows the block move's reach from its home at 0x340000"
fi

if command -v clang >/dev/null 2>&1; then
    CLANG=clang
elif [ -x "$HOME/qemu-root/usr/bin/clang" ]; then
    CLANG="$HOME/qemu-root/usr/bin/clang"
else
    echo "FAIL: no clang found (system or ~/qemu-root) — the EFI loader is built with it" >&2
    exit 1
fi
command -v xorriso >/dev/null 2>&1 || { echo "FAIL: no xorriso found" >&2; exit 1; }
command -v mformat >/dev/null 2>&1 || { echo "FAIL: no mtools found (mformat)" >&2; exit 1; }
command -v mcopy >/dev/null 2>&1 || { echo "FAIL: no mtools found (mcopy)" >&2; exit 1; }
command -v as >/dev/null 2>&1 || { echo "FAIL: no assembler found (as) — the BIOS bootloader is built with it" >&2; exit 1; }
command -v ld >/dev/null 2>&1 || { echo "FAIL: no linker found (ld) — both bootloaders are linked with it" >&2; exit 1; }
command -v python3 >/dev/null 2>&1 || { echo "FAIL: no python3 found — the EFI application's subsystem patch is laid with it" >&2; exit 1; }

WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT
mkdir -p "$WORK/root/boot" "$(dirname "$ISO_OUT")"

cp "$KERNEL_FILE" "$WORK/root/boot/cardnull.elf"
cp "$SETTINGS_FILE" "$WORK/root/boot/settings.bin"
cp "$FEATHER_FILE" "$WORK/root/boot/feather.fea"
cp "$PAINT_FILE" "$WORK/root/boot/paint.fea"
cp "$CALC_FILE" "$WORK/root/boot/calc.fea"
cp "$FACE_FILE" "$WORK/root/boot/face.fea"
cp "$DESKPIC_FILE" "$WORK/root/boot/deskpic.bin"
cp "$CHIRPY_FILE" "$WORK/root/boot/chirpy.fea"
if [ -n "$PICTURES_FILE" ]; then
    cp "$PICTURES_FILE" "$WORK/root/boot/pictures.fea"
fi
if [ -n "$TUNES_FILE" ]; then
    cp "$TUNES_FILE" "$WORK/root/boot/tunes.fea"
fi

# The BIOS door: Cardnull's own bootloader (Stone 11),
# assembled from boot/cardnull-boot.asm and linked flat at
# 0x7C00, padded to whole sectors — the El Torito catalog's
# load size spans the whole image, so the firmware lays it
# all at the doorstep and it runs as one stage.
as --32 -o "$WORK/boot.o" boot/cardnull-boot.asm
ld -m elf_i386 -Ttext 0x7C00 --oformat binary -o "$WORK/root/boot/boot.img" "$WORK/boot.o"
BOOT_SIZE=$(wc -c < "$WORK/root/boot/boot.img")
BOOT_SECTORS=$(( (BOOT_SIZE + 511) / 512 ))
truncate -s $(( BOOT_SECTORS * 512 )) "$WORK/root/boot/boot.img"

# The EFI door: Cardnull's own EFI loader (Stone 16),
# compiled from boot/cardnull-efi.c and its handover
# (boot/cardnull-efi-hand.S), linked as a PE file, and
# patched to the EFI application kind (subsystem 10) —
# the two bytes at the PE optional header's +68 that the
# firmware reads to know what it is loading.
mkdir -p "$WORK/esp/EFI/BOOT" "$WORK/esp/boot"
"$CLANG" --target=x86_64-pc-windows-gnu -ffreestanding -nostdinc \
    -fno-stack-protector -fno-builtin -mno-red-zone -O1 \
    -c boot/cardnull-efi.c -o "$WORK/efi.o"
"$CLANG" --target=x86_64-pc-windows-gnu -ffreestanding \
    -c boot/cardnull-efi-hand.S -o "$WORK/efi-hand.o"
ld -mi386pep -e efi_main "$WORK/efi.o" "$WORK/efi-hand.o" \
    -o "$WORK/esp/EFI/BOOT/BOOTX64.EFI"
python3 - "$WORK/esp/EFI/BOOT/BOOTX64.EFI" <<'PYEOF'
import struct
import sys
path = sys.argv[1]
data = bytearray(open(path, "rb").read())
pe = struct.unpack_from("<I", data, 0x3C)[0]
assert data[pe:pe + 4] == b"PE\0\0", "not a PE file"
struct.pack_into("<H", data, pe + 4 + 20 + 68, 10)  # EFI application
open(path, "wb").write(data)
PYEOF
cp "$KERNEL_FILE" "$WORK/esp/boot/cardnull.elf"
cp "$SETTINGS_FILE" "$WORK/esp/boot/settings.bin"
cp "$FEATHER_FILE" "$WORK/esp/boot/feather.fea"
cp "$PAINT_FILE" "$WORK/esp/boot/paint.fea"
cp "$CALC_FILE" "$WORK/esp/boot/calc.fea"
cp "$FACE_FILE" "$WORK/esp/boot/face.fea"
cp "$DESKPIC_FILE" "$WORK/esp/boot/deskpic.bin"
cp "$CHIRPY_FILE" "$WORK/esp/boot/chirpy.fea"
if [ -n "$PICTURES_FILE" ]; then
    cp "$PICTURES_FILE" "$WORK/esp/boot/pictures.fea"
fi
if [ -n "$TUNES_FILE" ]; then
    cp "$TUNES_FILE" "$WORK/esp/boot/tunes.fea"
fi
dd if=/dev/zero of="$WORK/root/boot/efi.img" bs=1M count=8 2>/dev/null
mformat -i "$WORK/root/boot/efi.img" ::
mcopy -i "$WORK/root/boot/efi.img" -s "$WORK/esp/EFI" ::
mcopy -i "$WORK/root/boot/efi.img" -s "$WORK/esp/boot" ::

xorriso -as mkisofs -o "$ISO_OUT" \
    -b boot/boot.img -no-emul-boot -boot-load-size "$BOOT_SECTORS" \
    -eltorito-alt-boot -e boot/efi.img -no-emul-boot \
    "$WORK/root" 2>/dev/null

SIZE=$(wc -c < "$ISO_OUT")
SHA=$(sha256sum "$ISO_OUT" | awk '{print $1}')
echo "Built $ISO_OUT ($SIZE bytes)"
echo "sha256: $SHA"
