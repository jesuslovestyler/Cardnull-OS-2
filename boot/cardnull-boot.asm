# Cardnull's own doorman — the BIOS boot loader of
# Cardnull OS 2 (Stone 11). Public domain, like everything
# in Cardnull.
#
# This is the disc's BIOS door: an El Torito no-emulation
# boot image. The firmware loads the whole image at
# 0x7C00 (the catalog's load size spans it), and this code
# does the rest, in the open:
#
#   1. It reads the disc itself, through the BIOS's own
#      disc services (int 13h, the extended read), walking
#      the ISO9660 filesystem from the primary volume
#      descriptor: root directory, then BOOT, then the
#      eight files — CARDNULL.ELF, SETTINGS.BIN,
#      FEATHER.FEA, PAINT.FEA, CALC.FEA, FACE.FEA,
#      DESKPIC.BIN, the desktop's picture (Stone 84),
#      and CHIRPY.FEA, the first browser's feather
#      (Stone 85) — each staged in low memory; the
#      picture in windows of 32 KiB, each window
#      carried up to its high home at once, for the
#      low ground the system fills has no room to
#      hold it whole.
#   2. It asks the machine its memory map (int 15h, E820)
#      and lays the multiboot information down: the map,
#      the memory figures, and a module table for the
#      modules that ride with the system.
#   3. When the system's own header asks for a picture
#      screen (the multiboot video request, Stone 9), it
#      sets the matching VESA mode with its linear
#      framebuffer and writes the grant into the
#      information — address, pitch, size, and the color
#      fields' places — exactly as the loader before it
#      did. When the header does not ask, the machine
#      stays in its text mode and no grant is written.
#   4. It opens the A20 line, steps into 32-bit protected
#      mode with paging off, lays the system's ELF
#      segments where they belong and the modules above
#      them, and hands over: the multiboot mark in EAX,
#      the information's address in EBX, interrupts off.
#
# It borrows nothing at the door: no GRUB stands here any
# more — and since Stone 16 none stands at the EFI door
# either; both doors are Cardnull's own. If anything it
# needs is not found — the disc services, a file, the
# system's shape — it says so on the screen in plain
# words and stops, rather than handing over a machine
# half-laid.
#
# Stone 17 taught this doorman the second road it now
# walks: the stick. The stick image is this same disc's
# bytes with a master boot record at its head (boot/
# cardnull-mbr.asm) that loads this loader from the
# sectors after it; the firmware hands over a hard
# disc's drive number, and this loader's reads — told
# in the CD's 2048-byte sectors everywhere above — are
# translated at the packet by the device's own sector
# measure, asked once at the door (int 13h AH=48). The
# ISO filesystem is walked exactly as on the CD; only
# the reckoning of its sectors changes.
#
# Stone 50 teaches it where on a hard disc the image
# may stand. Installed onto a computer's own disk, the
# image does not stand at the device's head — the
# keeping lives there (the card, the notes, the
# picture, in diskkeep.nifla's places) — but past the
# keeping's ground, and the master boot record the
# installer laid at the head names the image's first
# sector in its partition table. On the hard-disc road
# this loader reads that record once, before the walk,
# and reckons every read from the named beginning
# (read_dap adds it after its translation). On the CD
# road nothing is read and nothing changes; on the
# stick the table names 0, and the road is the road it
# always was.
#
# Memory, while the doorman works (all low, all its own):
#   0x1000  one disc sector, read and re-read
#   0x2000  the VESA information blocks
#   0x4000  the multiboot information
#   0x4400  the module table (nine entries since
#           Stone 103: the six of Stone 85, Chirpy's
#           own seventh, and two berths — the eighth
#           and ninth — for the feathers still to come)
#   0x4800  the memory map, as the BIOS gave it
#   0x7C00  this loader (its stack grows down from here)
#   0x10000 the settings module, staged (up to 2 KiB)
#   0x10800 the feather, staged (up to 6 KiB) — the
#           feather carries its card at its own head
#           (Nifla Stone 20); no card module rides anymore
#   0x12000 the paint feather, staged (Stone 24: the
#           second feather, its own card at its own head,
#           received through the same door) — its claim is
#           8 KiB
#   0x14000 the calculator feather, staged (Stone 30:
#           the third feather, its own card at its own
#           head, received through the same door), its
#           16 KiB claim ending at 0x18000
#   0x18000 the face feather, staged (Stone 64: the
#           fourth feather, its own card at its own head,
#           received through the same door), its 8 KiB
#           claim ending at 0x1A000 — in the free ground
#           above the calculator's claim, below the
#           stack's top, inside no other stage's claim
#   0x1A000 the Chirpy feather, staged (Stone 85: the
#           fifth feather, the first browser, its own
#           card at its own head, received through the
#           same door), its 20 KiB claim ending at
#           0x1F000 — in the free ground above the face
#           feather's claim, ending at the stack's top,
#           inside no other stage's claim
#   0x1F000 the protected-mode stack's top (Stone 43:
#           tucked into the free ground between the
#           module stages and the system stage — see the
#           note below)
#   0x20000 the staging window (Stone 43: the system
#           file was brought down the hill to here from
#           0x40000 — see the note below; Stone 81: the
#           file staged only as far as the copy loop
#           carries home — see its note below; Stone
#           84: one 32 KiB window stands here at a
#           time — the system's windows and the
#           picture's windows alike pass through it on
#           their way up the bounce, and nothing is
#           staged whole below the wall anymore;
#           Stone 103: the two berths' windows pass
#           through it too, on their way into the
#           modules' row — the low stages below are
#           full, and this window is their only road)
#           may stand inside that span; the segment it
#           carries home ends below the firmware's
#           reserved ground at 0xA0000, and the staged
#           span itself must never cross it
# (The modules' stages stand above the system's WHOLE
# stage, all 256 KiB of its claim: the system's file is
# staged entire, and any byte of it may be wanted by the
# segment copies that follow. They once stood at 0x60000
# and 0x62000, inside the claim, on the reckoning that
# the system's text ended well below them — true until
# the feather door's growth in the Stone 20 adoption
# carried the text's tail, and its GDT with it, across
# the settings stage's line: the staged settings then
# overwrote the GDT's code descriptor, and the system
# died at its first far jump. Measured on the bench
# (November 15, 2026) and moved in the open: nothing may
# stage inside another stage's claim again. The claim
# itself grew at Stone 26 (November 16, 2026), by the
# same measure and for the same reason: Stone 26's code
# carried the staged file's span past the 192 KiB line
# (its text reaching 0x719AD in the stage), the staged
# settings splashed its tail again, and the machine
# never rose — reproduced on the bench, the stages
# moved above the new whole claim, and the feather's
# 56 KiB claim ends where the paint feather's stage
# begins, as it did before. The claim grew again at
# Stone 29 (November 16, 2026), by the same measure and
# for the same reason: Stone 29's verse window carried
# the staged file's span to 234,640 bytes, past the
# 224 KiB line, so the claim stands at 256 KiB now and
# the module stages stand above the whole of it —
# settings at 0x80000, the feather at 0x82000 (its
# 56 KiB claim ending where the paint feather's stage
# begins, as before), the paint feather at 0x90000,
# all below the firmware's own reserved ground. Stone
# 30 (November 16, 2026) laid a fourth module's stage
# the same way: the paint feather's claim stands at
# 32 KiB and the calculator feather stages at 0x98000,
# its 32 KiB claim ending at 0xA0000, where the
# firmware's reserved ground begins — no stage stands
# inside another's claim, as always. The claim grew
# again at Stone 32 (November 16, 2026), by the same
# measure and for the same reason: Stone 32's modern
# USB road carried the staged file's span past the
# 256 KiB line, so the claim stands at 320 KiB now and
# the module stages stand above the whole of it —
# settings at 0x90000, the feather at 0x90800, the
# paint feather at 0x92000, and the calculator feather
# at 0x94000, its claim ending at 0x98000. Above the
# raised claim there stand only 64 KiB before the
# firmware's reserved ground at 0xA0000, so the
# modules' claims stand at their tight measures now —
# 2, 6, 8, and 16 KiB, each with room over its file as
# it stands — and a module that outgrows its claim
# must move the stages again, as always. The claim
# grew once more at Stone 40 (November 19, 2026), by
# the same measure and for the same reason: Stone
# 40's naming in the files window carried the staged
# segment's end past the 320 KiB line, so the claim
# stands at 352 KiB now and the module stages stand
# in the 32 KiB above the calculator's old claim —
# settings at 0x98000, the feather at 0x98800, the
# paint feather at 0x9A000, and the calculator
# feather at 0x9C000, its 16 KiB claim ending at
# 0xA0000 exactly, where the firmware's reserved
# ground begins, as its claim ended there in Stone
# 30's first laying. The modules' claims keep their
# tight measures — 2, 6, 8, and 16 KiB, each with
# room over its file as it stands — and no stage
# stands inside another's claim, as always. There
# is no low ground left above this laying: a system
# that outgrows the 352 KiB claim must find its
# stages another road, and this note says so plainly
# for whoever comes next. Stone 41 (November 20,
# 2026) found that road, and found the laying above
# broken in a way none of the raisings had seen: the
# 352 KiB claim was a fiction the file itself had
# outgrown — the system file stands at 483,936
# bytes, so its stage runs from 0x40000 to 0xB6260
# and swallowed both the module stages at
# 0x98000–0xA0000 and the protected-mode stack's
# top at 0x8F000, which none of the claim raisings
# had ever moved. This doorman's own pushes in the
# segment-copy loop below then landed inside the
# staged file and overwrote the system's code, and
# the staged settings and feather overwrote the
# segment's tail of strings; on the running desktop
# a pointer press derailed on the overwritten code,
# faulted, and reset the machine, wearing the look
# of a window closing. Found by a full-image diff
# of the running kernel against its file, and fixed
# by moving the stack's top to 0x3F000 — below the
# system stage, above this loader's own data, which
# ends below 0x10000 — and the four module stages
# to the free low ground between that data and the
# stage, at the addresses the map above now tells.
# Proved on the bench the same day: a press no
# longer resets the machine, and the running kernel
# stands byte-identical to its file across the
# whole segment but for one bit the CPU itself sets
# in the GDT. And the build now checks this laying
# on every build (build-iso.sh), by the file's own
# size and never the claim, so the class cannot
# return silently.)
# Stone 43 (November 24, 2026) outgrew the low ground
# from the other side: the USB stick's library carried
# the system's segment — the part of the staged file
# the copy loop below actually carries home — past
# the line every raising had stopped short of. Its
# span in the stage, running from 0x40000, crossed
# 0xA0000, where the firmware's reserved ground
# begins: the segment's tail bytes were lost into
# that ground as they were staged, and the running
# system wore the loss as small wrongnesses on the
# desktop — an icon's name read blank, a window's
# reckoning astray, a feather's visit failing — while
# the text face, which another road loads, stood
# whole, and every direct-loaded proof stood green.
# The Stone 41 check watched the span against the
# stages and the stack but never against the reserved
# ground, so the class returned silently in this new
# dress; it is pinned now by the bench's own measure
# (a segment ending at 0x9F338 in the stage stands
# whole, one ending at 0xA06C0 is corrupt). The stage
# could not simply be raised: this loader stages
# through the firmware's own disc service, whose
# addressing is a segment and an offset and cannot
# reach past its first megabyte's end. So the stage
# came DOWN the hill instead, to 0x20000 — the
# segment's span ends at 0x839D7 there, with the
# whole reserved ground above it untouched — and the
# protected-mode stack, which Stone 41 had set at
# 0x3F000 inside what is now the staged span, tucked
# itself into the free ground between the module
# stages and the stage, its top at 0x1F000. The build
# check now measures the segment's own end from the
# file's header and holds it below 0xA0000, so this
# class too stops the build loudly if it ever
# returns. The low ground is full again, as the note
# above always said it would be: the segment has
# 116,265 bytes of room left under the wall, and a
# system that outgrows that must stage by a road
# this loader does not yet have — a bounce through
# protected mode, most likely — and whoever builds
# it should expect to prove it the way this stone
# proved its own road: by the running kernel standing
# byte-identical to its file.
# Stone 81 (December 14, 2026) found the class Stone
# 43 named, wearing a third dress. The system file
# grew to 699,112 bytes — its segment still ending
# at 0x9FAFA in the stage, within the wall, as the
# build's check measures it — but the file was still
# staged ENTIRE, so the staged span ran from 0x20000
# to 0xCAAA8: through the firmware's picture ground
# at 0xA0000 (whose bytes landing in the text buffer
# painted the screen with the file's own string
# table — the spray the census saw) and on into the
# ground at 0xC0000 where, on the q35 laying, the
# firmware's picture code stands shadowed in RAM.
# The staging overwrote that code with the file's
# tail; when this loader then asked the firmware for
# a picture, the call walked into the overwritten
# ground and never returned, and the desktop never
# rose. On the ordinary laying the same writes are
# turned away from the shadow, the firmware stands,
# and the machine rises — which is why the fault
# wore one machine shape's face and not the other's.
# The build's check watched the segment's end and
# the stages, never the staged span's own end
# against the wall, so the class returned silently
# again. The healing is in the staging itself: the
# loader now stages the system's head, reckons the
# loadable end from the file's own program headers —
# the same measure the build's check takes — and
# stages to that end and no further; the file's tail
# of symbol and string tables, which no one reads,
# never enters low memory at all. And the build's
# check now holds the staged span itself, sector-
# rounded as the staging rounds it, below 0xA0000,
# so the class stops the build loudly if it ever
# returns. The room is thin and this note says so
# plainly: the staged span ends at 0xA0000's very
# doorstep as the file stands — a segment that grows
# one more disc sector crosses the wall in the
# staging, the build will refuse it, and the road
# Stone 43 foresaw, a bounce through protected mode,
# is then the only road onward.
# Stone 82 (December 14, 2026) taught this doorman to
# ask again. On the stick's road the firmware's disc
# service falters on scattered reads — its own debug
# voice names a transmission timeout — and returns a
# refusal for a read it can perfectly well make: the
# descriptor read in one boot, a staged sector in
# another, never the same one twice, and the door
# refused the whole boot for it. Read out of a halted
# doorman, its reckonings stood true (the sector
# measure asked and answered, the image's beginning
# at 0); the reads themselves were the fault. Asked
# again, the very same read answers — in the observed
# boots never needing more than three askings. So
# read_dap now asks again, up to eight askings in
# all, laying the packet fresh from its kept
# translation each time (the firmware writes its own
# reckoning back into a faltering packet — its count
# was seen standing at nothing afterwards). A device
# that refuses eight times is refused in earnest, and
# the plain words stand as before. The record says
# plainly what the bench could not prove: why the
# firmware's USB road falters at all is beyond this
# bench's telling — but a doorman that asks a
# faltering service again is right on any road, for
# real sticks falter exactly so when they wake.
# Stone 84 (December 14, 2026) brought the desktop its
# picture, and the picture is too big for the low
# ground: Tyler's stained-glass art rides the disc as
# a seventh file, DESKPIC.BIN — a quarter of a
# megabyte as it stands — and the low megabyte is
# full: the system's own stage ended at the wall, the
# modules keep their stages below it, and no span of
# low memory stands free to hold the picture whole.
# So the picture is staged in windows of 32 KiB
# through the system's stage at 0x20000, and each
# window is carried up to the picture's home at
# 0x340000 by the firmware's own block move (int 15h
# AH=87), the bounce through the machine's high
# memory that Stone 43 foresaw when it named the road
# this loader would one day need.
#
# And the same bounce became the system's own road in
# this stone, for the wall Stone 81 left standing was
# crossed by this stone's own growth: the picture's
# lift and painter carried the system's loadable end
# a thousand bytes past 0xA0000's line, and the
# build's check refused the disc, loudly, as it was
# built to do. So the system is staged in windows
# too: its head is read and its loadable end reckoned
# exactly as Stone 81 taught, then window after
# window is read and carried up to the system's high
# home at 0x400000, from which the protected-mode
# laying below reads its segments. The low stage
# holds one 32 KiB window and nothing more; the wall
# is down; and neither the system nor the picture
# ever stands staged whole in low memory again. On
# the far side the picture is named in the module
# table's sixth entry, already home; the system lifts
# it in its first breath like the rest.
#
# Stone 85 (December 14, 2026) brought the first
# browser's feather: CHIRPY.FEA rides as an eighth
# file and a seventh module, staged at 0x1A000 in
# the free ground above the face feather's stage —
# the last of the low ground, its claim ending at
# the stack's top — and laid in the modules' row
# after the face feather, named in the table's
# seventh entry. Nothing else in this loader
# changed: the browser's wire is the system's own
# road, and the feather is received through the
# same door as its sisters.
# and on the far side of the step into protected mode:
#   0x300000 the modules, laid in a row — the settings
#           and the five feathers (Stone 85)
#   0x340000 the desktop picture (Stone 84), carried
#           up window by window before the step
#
# Assembled flat and linked at 0x7C00 by build-iso.sh.

    .intel_syntax noprefix
    .code16
    .text
    .globl _start
_start:
    cli
    xor ax, ax
    mov ds, ax
    mov es, ax
    mov ss, ax
    mov sp, 0x7C00
    sti
    mov [bootdrive], dl

    # The extended disc services are the road in.
    mov ah, 0x41
    mov bx, 0x55AA
    mov dl, [bootdrive]
    int 0x13
    jc fail_services
    cmp bx, 0xAA55
    jne fail_services

    # The device's own sector measure (Stone 17). The
    # ISO's reckoning in this loader is the CD's: one
    # sector is 2048 bytes, and the volume descriptor
    # stands at sector 16. A hard disc's sectors — and a
    # USB stick's, booted as one — are 512 bytes, so the
    # same descriptor stands at device sector 64 there.
    # AH=48 tells the measure; read_dap translates every
    # read by it (four device sectors to an ISO sector,
    # the address multiplied by four). If the question
    # fails, or the answer is anything but 512, the CD
    # measure stands — the road this loader has always
    # walked, byte for byte as before.
    mov word ptr [drvparams], 30
    mov si, offset drvparams
    mov ah, 0x48
    mov dl, [bootdrive]
    int 0x13
    jc sec_known
    cmp word ptr [drvparams + 24], 512
    jne sec_known
    mov word ptr [sec_mult], 4
    mov byte ptr [sec_shift], 2
sec_known:

    # Where the image begins on this device (Stone 50).
    # On a hard disc the system may stand installed past
    # the keeping's ground rather than at the device's
    # head: the master boot record that brought this
    # loader in names the image's first sector in its
    # partition table, and every read below is reckoned
    # from that beginning (read_dap adds it, in device
    # sectors, after its translation). The beginning is
    # read here, once, from the device's first sector —
    # read raw, before any reckoning stands — and only
    # on the hard-disc road: a CD's road has no record
    # to consult and its beginning is its head, as the
    # stick's is too (its table names 0, so a stick
    # reads exactly as it always has). A read that
    # fails leaves the beginning at 0 — the head of the
    # device, the road this loader has always walked.
    cmp word ptr [sec_mult], 4
    jne base_known
    mov word ptr [dap_count], 1
    mov word ptr [dap_buf_off], 0x1000
    mov word ptr [dap_buf_seg], 0
    mov dword ptr [dap_lba], 0
    mov dword ptr [dap_lba + 4], 0
    mov si, offset dap
    mov ah, 0x42
    mov dl, [bootdrive]
    int 0x13
    jc base_known
    mov eax, dword ptr [0x1000 + 454]
    mov [img_base], eax
base_known:

    # A20: the fast gate at port 0x92.
    in al, 0x92
    or al, 2
    and al, 0xFE
    out 0x92, al

    # ---- the volume descriptor: LBA 16 ----
    mov word ptr [dap_count], 1
    mov word ptr [dap_buf_off], 0x1000
    mov word ptr [dap_buf_seg], 0
    mov dword ptr [dap_lba], 16
    mov dword ptr [dap_lba + 4], 0
    call read_dap
    jc fail_disc
    cmp byte ptr [0x1000], 1
    jne fail_disc
    # (the "CD001" mark, checked byte by byte)
    cmp byte ptr [0x1001], 0x43   # 'C'
    jne fail_disc
    cmp byte ptr [0x1002], 0x44   # 'D'
    jne fail_disc
    cmp byte ptr [0x1003], 0x30   # '0'
    jne fail_disc
    cmp byte ptr [0x1004], 0x30   # '0'
    jne fail_disc
    cmp byte ptr [0x1005], 0x31   # '1'
    jne fail_disc

    # The root directory's record stands at 0x1000 + 156:
    # its extent (LBA) at +2, its length at +10.
    mov eax, dword ptr [0x1000 + 156 + 2]
    mov [dir_lba], eax
    mov eax, dword ptr [0x1000 + 156 + 10]
    mov [dir_len], eax

    # Find BOOT in the root.
    mov si, offset name_boot
    call find_in_dir
    jc fail_files
    mov [dir_lba], eax
    mov eax, [found_len]
    mov [dir_len], eax

    # The files, each staged — the system first.
    mov si, offset name_kernel
    call find_in_dir
    jc fail_files
    mov [sys_lba], eax
    mov eax, [found_len]
    mov [kernel_len], eax
    # The system is staged only as far as the copy loop
    # below can carry home (Stone 81): the file's tail
    # past its segments — its symbol and string tables —
    # is never read by anyone, and staging it entire
    # carried the span across the firmware's reserved
    # ground and, on the q35 laying, across the
    # firmware's own shadowed picture code, which the
    # asking below then called into and never returned
    # from. So: first the head — 8192 bytes hold the
    # ELF header, its program headers, and the mark's
    # hunting ground — then the loadable end reckoned
    # from those headers, then the file staged to that
    # end and no further.
    #
    # Stone 84: the staging itself is windowed now, and
    # each window is carried up to the system's high
    # home at 0x400000 before the next is read — the
    # bounce Stone 43 foresaw and Stone 81 named as the
    # only road onward once a segment's growth crossed
    # the wall. This stone's own growth crossed it: the
    # desktop picture's lift and painter carried the
    # loadable end a thousand bytes past the wall's
    # line, and the build's check refused the disc.
    # The low stage now holds one window of 32 KiB and
    # nothing more, the wall is down, and the system
    # may grow to the block move's reach — the build's
    # check holds that law now, in the span's place.
    cmp dword ptr [kernel_len], 8192
    jbe sys_ph_done           # a file no bigger than
                              # its head: no headers
                              # are read, and the
                              # fallback below rules
    mov dword ptr [found_len], 8192
    mov edi, 0x20000
    mov eax, [sys_lba]
    call stage_file
    jc fail_disc
    mov dword ptr [sys_tail], 0
    mov ax, 0x2000
    mov es, ax
    mov di, word ptr es:[28]        # e_phoff
    movzx ecx, word ptr es:[44]     # e_phnum
    movzx ebx, word ptr es:[42]     # e_phentsize
sys_ph_loop:
    test ecx, ecx
    jz sys_ph_done
    cmp dword ptr es:[di], 1        # PT_LOAD
    jne sys_ph_next
    mov eax, dword ptr es:[di + 4]
    add eax, dword ptr es:[di + 16]
    cmp eax, [sys_tail]
    jbe sys_ph_next
    mov [sys_tail], eax
sys_ph_next:
    add di, bx
    dec ecx
    jmp sys_ph_loop
sys_ph_done:
    xor ax, ax
    mov es, ax
    # The span to carry up: the loadable end, or the
    # file's whole length when no segment stood in the
    # headers (the old fallback), rounded up to the
    # disc sector as the staging rounds it.
    mov eax, [sys_tail]
    test eax, eax
    jnz sys_span_set
    mov eax, [kernel_len]
sys_span_set:
    add eax, 2047
    and eax, 0xFFFFF800
    mov [sys_span], eax
    mov dword ptr [sys_off], 0
sys_win_loop:
    mov eax, [sys_span]
    sub eax, [sys_off]
    jz sys_win_done
    cmp eax, 0x8000
    jbe sys_win_piece
    mov eax, 0x8000
sys_win_piece:
    mov [found_len], eax
    mov [bounce_len], eax
    add eax, 1
    shr eax, 1
    mov [bounce_words], ax
    mov eax, [sys_off]
    shr eax, 11
    add eax, [sys_lba]
    mov edi, 0x20000
    call stage_file
    jc fail_disc
    mov dword ptr [bounce_src], 0x20000
    mov eax, [sys_off]
    add eax, 0x400000
    mov [bounce_dest], eax
    call bounce_move
    jc fail_lay
    mov eax, [bounce_len]
    add [sys_off], eax
    jmp sys_win_loop
sys_win_done:

    mov si, offset name_settings
    call find_in_dir
    jc fail_files
    mov edi, 0x10000
    call stage_file
    jc fail_disc
    mov eax, [found_len]
    mov [settings_len], eax

    mov si, offset name_feather
    call find_in_dir
    jc fail_files
    mov edi, 0x10800
    call stage_file
    jc fail_disc
    mov eax, [found_len]
    mov [feather_len], eax

    mov si, offset name_paint
    call find_in_dir
    jc fail_files
    mov edi, 0x12000
    call stage_file
    jc fail_disc
    mov eax, [found_len]
    mov [paint_len], eax

    mov si, offset name_calc
    call find_in_dir
    jc fail_files
    mov edi, 0x14000
    call stage_file
    jc fail_disc
    mov eax, [found_len]
    mov [calc_len], eax

    mov si, offset name_face
    call find_in_dir
    jc fail_files
    mov edi, 0x18000
    call stage_file
    jc fail_disc
    mov eax, [found_len]
    mov [face_len], eax

    mov si, offset name_chirpy
    call find_in_dir
    jc fail_files
    mov edi, 0x1A000
    call stage_file
    jc fail_disc
    mov eax, [found_len]
    mov [chirpy_len], eax

    # ---- the memory map (int 15h, E820) ----
    # Each entry is laid in the multiboot shape: a size
    # word (20) first, then the BIOS's own twenty bytes.
    mov di, 0x4800
    xor ebx, ebx
    mov dword ptr [mmap_count], 0
mmap_loop:
    mov dword ptr [di], 20
    add di, 4
    mov eax, 0xE820
    mov ecx, 20
    mov edx, 0x534D4150
    int 0x15
    jc mmap_drop
    cmp eax, 0x534D4150
    jne mmap_drop
    add di, 20
    inc dword ptr [mmap_count]
    test ebx, ebx
    jnz mmap_loop
    jmp mmap_done
mmap_drop:
    sub di, 4
mmap_done:
    # mem_lower: KiB below 1 MiB, from the BIOS's own word.
    mov ah, 0x88
    int 0x15
    jc mmap_fig_default
    mov [mem_upper_kb], ax
    jmp mmap_fig_done
mmap_fig_default:
    mov word ptr [mem_upper_kb], 0
mmap_fig_done:

    # The system's head stands in the stage again for
    # the asking below (Stone 84): the windows carried
    # the system up as they were read, so the stage
    # holds the file's last window, not its head. The
    # head's four sectors are read once more — cheap
    # against the whole, and the asking reads nothing
    # else from the stage.
    mov eax, [kernel_len]
    cmp eax, 8192
    jbe head_back_set
    mov eax, 8192
head_back_set:
    mov [found_len], eax
    mov edi, 0x20000
    mov eax, [sys_lba]
    call stage_file
    jc fail_disc

    # ---- does the system ask for a picture? ----
    # Its multiboot header stands in the staged file's
    # first 8192 bytes (the file begins with its ELF
    # header; the multiboot header rides in its first
    # segment): the mark 0x1BADB002, then its flags; the
    # third flag (4) is the video request, and the asked
    # shape stands at +32/+36/+40 from the mark.
    mov dword ptr [want_video], 0
    mov ax, 0x2000
    mov es, ax
    xor di, di
    mov ecx, 8192
mark_scan:
    cmp dword ptr es:[di], 0x1BADB002
    je mark_found
    add di, 4
    sub ecx, 4
    jnz mark_scan
    jmp video_decided
mark_found:
    mov [mb_off], di
    mov eax, dword ptr es:[di + 4]
    test eax, 4
    jz video_decided
    mov dword ptr [want_video], 1
video_decided:
    xor ax, ax
    mov es, ax

    cmp dword ptr [want_video], 0
    je info_lay
    call try_video
    # try_video sets video_ok when a mode was set and its
    # grant recorded into the fb_* words below.

    # ---- the desktop picture (Stone 84) ----
    # The picture rides as a seventh file, too big to
    # stage whole in the low ground. It is staged here
    # — after the system's head has served the asking
    # above, the stage's last real-mode work — in
    # windows of 32 KiB through the system's stage at
    # 0x20000, and each window is carried up to its
    # home at 0x340000 by the firmware's block move
    # before the next window is read. The module table
    # below names it as the sixth module, already home.
    mov si, offset name_deskpic
    call find_in_dir
    jc fail_files
    mov [pic_lba], eax
    mov eax, [found_len]
    mov [pic_len], eax
    mov dword ptr [pic_off], 0
pic_piece:
    mov eax, [pic_len]
    sub eax, [pic_off]
    jz pic_done
    cmp eax, 0x8000
    jbe pic_piece_set
    mov eax, 0x8000
pic_piece_set:
    mov [found_len], eax
    mov [bounce_len], eax
    add eax, 1
    shr eax, 1
    mov [bounce_words], ax
    mov eax, [pic_off]
    shr eax, 11
    add eax, [pic_lba]
    mov edi, 0x20000
    call stage_file
    jc fail_disc
    mov dword ptr [bounce_src], 0x20000
    mov eax, [pic_off]
    add eax, 0x340000
    mov [bounce_dest], eax
    call bounce_move
    jc fail_lay
    mov eax, [bounce_len]
    add [pic_off], eax
    jmp pic_piece
pic_done:

    # ---- the two berths (Stone 103) ----
    # Two more feathers are coming — a pictures feather
    # and a tunes feather — and the low stages are FULL:
    # they run contiguously from 0x10000 to the stack's
    # top at 0x1F000, with no free ground for two more
    # stages. So these two ride the picture's own road
    # (Stone 84): staged in windows of 32 KiB through
    # the system's stage at 0x20000, each window carried
    # up by the firmware's block move — not to a home of
    # their own, but into the modules' row itself, in
    # the row's next places after the Chirpy feather.
    # The table below names them as the eighth and ninth
    # modules. A berth may stand EMPTY: a disc that
    # carries no pictures or tunes file yet is not
    # refused at this door — the feather's absence is
    # the kernel's plain telling when it is asked for,
    # as with any feather not on the disc — so a failed
    # finding here lays a berth of no length and walks
    # on, where a missing sister above stops the door.
    mov dword ptr [picf_len], 0
    mov si, offset name_pictures
    call find_in_dir
    jc picf_laid
    mov [picf_lba], eax
    mov eax, [found_len]
    mov [picf_len], eax
    # Its place in the row: just past the Chirpy
    # feather, where the row's laying stands when the
    # six sisters have been laid in their order.
    mov eax, 0x300000
    add eax, [settings_len]
    add eax, [feather_len]
    add eax, [paint_len]
    add eax, [calc_len]
    add eax, [face_len]
    add eax, [chirpy_len]
    mov [picf_dest], eax
    mov dword ptr [picf_off], 0
picf_piece:
    mov eax, [picf_len]
    sub eax, [picf_off]
    jz picf_laid
    cmp eax, 0x8000
    jbe picf_piece_set
    mov eax, 0x8000
picf_piece_set:
    mov [found_len], eax
    mov [bounce_len], eax
    add eax, 1
    shr eax, 1
    mov [bounce_words], ax
    mov eax, [picf_off]
    shr eax, 11
    add eax, [picf_lba]
    mov edi, 0x20000
    call stage_file
    jc fail_disc
    mov dword ptr [bounce_src], 0x20000
    mov eax, [picf_off]
    add eax, [picf_dest]
    mov [bounce_dest], eax
    call bounce_move
    jc fail_lay
    mov eax, [bounce_len]
    add [picf_off], eax
    jmp picf_piece
picf_laid:
    # The tunes berth, the same road, in the row's next
    # place after the pictures berth — empty or filled,
    # the place is reckoned the same way.
    mov dword ptr [tunf_len], 0
    mov si, offset name_tunes
    call find_in_dir
    jc tunf_laid
    mov [tunf_lba], eax
    mov eax, [found_len]
    mov [tunf_len], eax
    mov eax, 0x300000
    add eax, [settings_len]
    add eax, [feather_len]
    add eax, [paint_len]
    add eax, [calc_len]
    add eax, [face_len]
    add eax, [chirpy_len]
    add eax, [picf_len]
    mov [tunf_dest], eax
    mov dword ptr [tunf_off], 0
tunf_piece:
    mov eax, [tunf_len]
    sub eax, [tunf_off]
    jz tunf_laid
    cmp eax, 0x8000
    jbe tunf_piece_set
    mov eax, 0x8000
tunf_piece_set:
    mov [found_len], eax
    mov [bounce_len], eax
    add eax, 1
    shr eax, 1
    mov [bounce_words], ax
    mov eax, [tunf_off]
    shr eax, 11
    add eax, [tunf_lba]
    mov edi, 0x20000
    call stage_file
    jc fail_disc
    mov dword ptr [bounce_src], 0x20000
    mov eax, [tunf_off]
    add eax, [tunf_dest]
    mov [bounce_dest], eax
    call bounce_move
    jc fail_lay
    mov eax, [bounce_len]
    add [tunf_off], eax
    jmp tunf_piece
tunf_laid:

info_lay:
    # ---- the multiboot information, at 0x4000 ----
    xor ax, ax
    mov es, ax
    mov di, 0x4000
    mov cx, 64
    xor ax, ax
    rep stosw
    # flags: memory (1) + modules (8) + map (64); the
    # picture grant adds 4096 when a mode was set.
    mov eax, 73
    cmp dword ptr [video_ok], 0
    je info_flags_done
    or eax, 4096
info_flags_done:
    mov dword ptr [0x4000], eax
    mov dword ptr [0x4004], 640
    mov eax, 0
    mov ax, [mem_upper_kb]
    mov dword ptr [0x4008], eax
    mov dword ptr [0x4014], 9          # mods_count (+20) — nine since Stone 103:
                                       # the eighth and ninth are the two berths,
                                       # empty until their feathers ride
    mov dword ptr [0x4018], 0x4400     # mods_addr (+24)
    mov eax, [mmap_count]
    imul eax, 24
    mov dword ptr [0x402C], eax        # mmap_length (+44)
    mov dword ptr [0x4030], 0x4800     # mmap_addr (+48)
    # The module table: nine entries of start, end,
    # and two quiet words. The modules are laid at
    # 0x300000 on the far side, in a row; their
    # lengths are known now. The sixth (Stone 84) is
    # the desktop picture, already home at 0x340000;
    # the seventh (Stone 85) is the Chirpy feather,
    # laid in the row after the face feather — its
    # start is the row's standing when the face
    # feather's entry is laid, kept in eax below.
    # The eighth and ninth (Stone 103) are the two
    # berths, laid in the row after Chirpy by the
    # windowed road above — or standing empty, start
    # and end together at the row's end, when no
    # pictures or tunes file rode this disc.
    mov eax, 0x300000
    mov dword ptr [0x4400], eax
    add eax, [settings_len]
    mov dword ptr [0x4404], eax
    mov dword ptr [0x4408], 0
    mov dword ptr [0x440C], 0
    mov dword ptr [0x4410], eax
    add eax, [feather_len]
    mov dword ptr [0x4414], eax
    mov dword ptr [0x4418], 0
    mov dword ptr [0x441C], 0
    mov dword ptr [0x4420], eax
    add eax, [paint_len]
    mov dword ptr [0x4424], eax
    mov dword ptr [0x4428], 0
    mov dword ptr [0x442C], 0
    mov dword ptr [0x4430], eax
    add eax, [calc_len]
    mov dword ptr [0x4434], eax
    mov dword ptr [0x4438], 0
    mov dword ptr [0x443C], 0
    mov dword ptr [0x4440], eax
    add eax, [face_len]
    mov dword ptr [0x4444], eax
    mov dword ptr [0x4448], 0
    mov dword ptr [0x444C], 0
    # The seventh entry (Stone 85): the Chirpy
    # feather, laid in the row where eax now stands
    # — the row's place just past the face feather.
    mov dword ptr [0x4460], eax
    add eax, [chirpy_len]
    mov dword ptr [0x4464], eax
    mov dword ptr [0x4468], 0
    mov dword ptr [0x446C], 0
    # The eighth entry (Stone 103): the pictures
    # berth, laid in the row where eax now stands —
    # the row's place just past the Chirpy feather,
    # carried up window by window above, or empty.
    mov dword ptr [0x4470], eax
    add eax, [picf_len]
    mov dword ptr [0x4474], eax
    mov dword ptr [0x4478], 0
    mov dword ptr [0x447C], 0
    # The ninth entry (Stone 103): the tunes berth,
    # in the row's place just past the pictures berth.
    mov dword ptr [0x4480], eax
    add eax, [tunf_len]
    mov dword ptr [0x4484], eax
    mov dword ptr [0x4488], 0
    mov dword ptr [0x448C], 0
    # The sixth entry (Stone 84): the desktop picture,
    # already home at 0x340000 — it was carried up
    # window by window before this laying, and no copy
    # below touches it.
    mov dword ptr [0x4450], 0x340000
    mov eax, 0x340000
    add eax, [pic_len]
    mov dword ptr [0x4454], eax
    mov dword ptr [0x4458], 0
    mov dword ptr [0x445C], 0
    # The picture grant's fields, when there is one.
    cmp dword ptr [video_ok], 0
    je info_done
    mov eax, [fb_addr]
    mov dword ptr [0x4058], eax
    mov dword ptr [0x405C], 0
    mov eax, [fb_pitch]
    mov dword ptr [0x4060], eax
    mov eax, [fb_width]
    mov dword ptr [0x4064], eax
    mov eax, [fb_height]
    mov dword ptr [0x4068], eax
    mov al, [fb_bpp]
    mov byte ptr [0x406C], al
    mov byte ptr [0x406D], 1           # type: direct color
    mov al, [fb_rpos]
    mov byte ptr [0x4070], al
    mov al, [fb_rsize]
    mov byte ptr [0x4071], al
    mov al, [fb_gpos]
    mov byte ptr [0x4072], al
    mov al, [fb_gsize]
    mov byte ptr [0x4073], al
    mov al, [fb_bpos]
    mov byte ptr [0x4074], al
    mov al, [fb_bsize]
    mov byte ptr [0x4075], al
info_done:

    # ---- the step into 32-bit protected mode ----
    cli
    lgdt [gdtr]
    mov eax, cr0
    or eax, 1
    mov cr0, eax
    jmp 0x08:pm_entry

# ----------------------------------------------------------------
# read_dap: one read through the packet at 'dap'.
# Carries the BIOS's own verdict in the carry flag.
# The callers always fill dap_lba (in the ISO's 2048-byte
# reckoning) and dap_count (= 1) afresh before calling;
# the translation into the device's own sector measure
# (Stone 17: four 512-byte sectors on a hard disc or a
# stick, one 2048-byte sector on a CD) happens here, in
# the packet itself, and no caller reads the packet back.
# Stone 50 adds the image's beginning to the translated
# address: on a device whose image stands at its head —
# every CD, and the stick — the beginning is 0 and the
# address is the translated one, exactly as before.
# Stone 82: a faltering read is asked again, up to
# eight askings in all. The translated packet is kept
# whole below (again_*), and each asking lays the
# packet fresh from the keeping, for the firmware
# writes its own reckoning back into a packet it
# falters on. Between askings the drive is woken with
# the disc service's own reset (AH=0): a faltering
# read can leave the firmware's road stalled — on the
# bench one boot's first reading refused eight plain
# askings in a row with the stage still empty — and
# the reset is the waking word every bootloader that
# asks again knocks with. The verdict that stands is
# the last asking's: carry clear when any asking was
# answered, carry set when eight refusals stand in a
# row.
read_dap:
    mov eax, [dap_lba]
    mov cl, byte ptr [sec_shift]
    shl eax, cl
    add eax, [img_base]
    mov [dap_lba], eax
    mov ax, [sec_mult]
    mov [dap_count], ax
    mov [again_lba], eax
    mov [again_count], ax
    mov ax, [dap_buf_off]
    mov [again_buf_off], ax
    mov ax, [dap_buf_seg]
    mov [again_buf_seg], ax
    mov word ptr [again_left], 7
read_ask:
    mov si, offset dap
    mov ah, 0x42
    mov dl, [bootdrive]
    int 0x13
    jnc read_done
    cmp word ptr [again_left], 0
    je read_refused
    dec word ptr [again_left]
    mov ah, 0x00
    mov dl, [bootdrive]
    int 0x13
    mov eax, [again_lba]
    mov [dap_lba], eax
    mov ax, [again_count]
    mov [dap_count], ax
    mov ax, [again_buf_off]
    mov [dap_buf_off], ax
    mov ax, [again_buf_seg]
    mov [dap_buf_seg], ax
    jmp read_ask
read_refused:
    stc
read_done:
    ret

# ----------------------------------------------------------------
# find_in_dir: SI names the file (a counted, NUL-ended name
# in this loader's data, compared against each record's
# name up to any ';' — the disc's version mark). The
# directory is [dir_lba]/[dir_len]. On success: carry
# clear, EAX = the file's extent LBA, [found_len] its
# length. On failure: carry set.
find_in_dir:
    mov [want_name], si
    mov eax, [dir_lba]
    mov [scan_lba], eax
    mov eax, [dir_len]
    mov [scan_left], eax
scan_sector:
    cmp dword ptr [scan_left], 0
    jle scan_fail
    mov word ptr [dap_count], 1
    mov word ptr [dap_buf_off], 0x1000
    mov word ptr [dap_buf_seg], 0
    mov eax, [scan_lba]
    mov dword ptr [dap_lba], eax
    mov dword ptr [dap_lba + 4], 0
    call read_dap
    jc scan_fail
    mov bx, 0x1000
scan_record:
    mov al, byte ptr [bx]
    test al, al
    jz scan_sector_next
    # Compare the record's name (at +33, counted at +32)
    # with the wanted name, up to ';' or the count's end.
    mov si, [want_name]
    lea di, [bx + 33]
    movzx cx, byte ptr [bx + 32]
scan_cmp:
    test cx, cx
    jz scan_cmp_end
    mov al, byte ptr [di]
    cmp al, 0x3B          # ';'
    je scan_cmp_end
    cmp al, byte ptr [si]
    jne scan_next
    inc si
    inc di
    dec cx
    jmp scan_cmp
scan_cmp_end:
    cmp byte ptr [si], 0
    jne scan_next
    # A match: extent at +2, length at +10.
    mov eax, dword ptr [bx + 2]
    mov edx, dword ptr [bx + 10]
    mov [found_len], edx
    clc
    ret
scan_next:
    movzx ax, byte ptr [bx]
    add bx, ax
    cmp bx, 0x1800
    jb scan_record
scan_sector_next:
    inc dword ptr [scan_lba]
    sub dword ptr [scan_left], 2048
    jmp scan_sector
scan_fail:
    stc
    ret

# ----------------------------------------------------------------
# stage_file: EAX = the file's extent LBA, [found_len] its
# length, EDI = the flat staging address (a multiple of
# 64 KiB in segment terms). Reads the file a sector at
# a time into its stage.
stage_file:
    mov [stage_lba], eax
    mov eax, edi
    shr eax, 4
    mov [stage_seg], ax
    mov word ptr [stage_off], 0
    mov eax, [found_len]
    add eax, 2047
    shr eax, 11
    mov [stage_left], eax
stage_loop:
    cmp dword ptr [stage_left], 0
    je stage_done
    mov word ptr [dap_count], 1
    mov ax, [stage_off]
    mov word ptr [dap_buf_off], ax
    mov ax, [stage_seg]
    mov word ptr [dap_buf_seg], ax
    mov eax, [stage_lba]
    mov dword ptr [dap_lba], eax
    mov dword ptr [dap_lba + 4], 0
    call read_dap
    jc stage_fail
    inc dword ptr [stage_lba]
    add word ptr [stage_off], 2048
    jnz stage_no_wrap
    add word ptr [stage_seg], 0x1000
stage_no_wrap:
    dec dword ptr [stage_left]
    jmp stage_loop
stage_done:
    clc
    ret
stage_fail:
    stc
    ret

# bounce_move: carry [bounce_words] words from
# [bounce_src] to [bounce_dest] — both 24-bit
# addresses — through the firmware's own block move
# (int 15h, AH=87), the service the AT's firmware has
# always offered for laying a thing above the first
# megabyte while the machine still stands in real
# mode. The table below is the service's own shape:
# a dummy descriptor, the table's own, the source's,
# the destination's, and two the firmware fills for
# its code and stack. Stone 84's road: the system's
# staged span up to its high home, and the desktop
# picture up window by window. Carry set = the move
# was refused (its AH tells why to whoever reads
# halted memory; the door's words stay plain).
bounce_move:
    mov di, offset bounce_gdt
    # the table's own descriptor
    mov word ptr [di + 8], 47
    mov word ptr [di + 10], di
    mov byte ptr [di + 12], 0
    mov byte ptr [di + 13], 0x93
    mov word ptr [di + 14], 0
    # the source's descriptor
    mov word ptr [di + 16], 0xFFFF
    mov eax, [bounce_src]
    mov word ptr [di + 18], ax
    shr eax, 16
    mov byte ptr [di + 20], al
    mov byte ptr [di + 21], 0x93
    mov word ptr [di + 22], 0
    # the destination's descriptor
    mov word ptr [di + 24], 0xFFFF
    mov eax, [bounce_dest]
    mov word ptr [di + 26], ax
    shr eax, 16
    mov byte ptr [di + 28], al
    mov byte ptr [di + 29], 0x93
    mov word ptr [di + 30], 0
    # the firmware's two, wiped for it to fill
    mov dword ptr [di + 32], 0
    mov dword ptr [di + 36], 0
    mov dword ptr [di + 40], 0
    mov dword ptr [di + 44], 0
    mov cx, [bounce_words]
    mov si, offset bounce_gdt
    xor ax, ax
    mov es, ax
    mov ah, 0x87
    int 0x15
    jc bounce_bad
    test ah, ah
    jnz bounce_bad
    clc
    ret
bounce_bad:
    stc
    ret

# ----------------------------------------------------------------
# try_video: find and set the VESA mode the system's
# header asks for (its width/height/depth at the staged
# file's +36/+40/+44), with the linear framebuffer. On
# success [video_ok] = 1 and the fb_* words hold the
# grant; on any failure the machine simply stays as it
# is, in text mode, and [video_ok] stays 0 — the system
# will draw its text face, as it honestly does when no
# picture is granted.
#
# The witness fix (November 15, 2026) hardened this
# walk against the ways one machine's picture firmware
# honestly answers differently from another's:
#   - Both information blocks are WIPED before each
#     asking, and the controller is asked with the
#     "VBE2" mark standing in its block, the standard's
#     own way of asking for the full answer. A field a
#     firmware does not write now reads as the nothing
#     it is, never as a former mode's leavings — the
#     walk once read its grant out of a block it had
#     never cleared, so one mode's framebuffer address
#     or pitch could be inherited by the next.
#   - The depth asked for is read from the system's own
#     header, as the width and height always were,
#     instead of being assumed.
#   - A mode whose block carries no framebuffer address
#     is no grant at all (an older firmware's shape,
#     which cannot be drawn on): the walk goes on.
#   - The pitch is taken from the block's scan-line
#     field; when that stands at nothing, from its
#     linear scan-line field; when both stand at
#     nothing, it is reckoned from the shape itself.
#   - A set is believed only when the firmware, asked
#     which mode now stands, names the chosen one (or
#     cannot answer the asking at all, in which case
#     the set's own success is the evidence there is).
#   - The walk is bounded, so a broken mode list can
#     not hang the door.
try_video:
    mov dword ptr [video_ok], 0
    # The controller's word (int 10h, AX=4F00), asked
    # into a wiped block with the "VBE2" mark standing
    # in it.
    mov di, 0x2000
    mov cx, 256
    xor ax, ax
    rep stosw
    mov dword ptr [0x2000], 0x32454256   # "VBE2"
    mov ax, 0x4F00
    mov di, 0x2000
    int 0x10
    cmp ax, 0x004F
    jne video_out
    cmp dword ptr [0x2000], 0x41534556   # "VESA"
    jne video_out
    # The mode list: a far pointer at +14.
    mov ax, [0x2000 + 16]
    mov [mode_ptr_seg], ax
    mov ax, [0x2000 + 14]
    mov [mode_ptr_off], ax
    mov word ptr [walk_left], 512
video_mode_loop:
    cmp word ptr [walk_left], 0
    je video_out
    dec word ptr [walk_left]
    mov es, [mode_ptr_seg]
    mov bx, [mode_ptr_off]
    mov ax, word ptr es:[bx]
    cmp ax, 0xFFFF
    je video_out
    add word ptr [mode_ptr_off], 2
    mov [mode_try], ax
    # The mode's own word (AX=4F01) — its block is
    # written to ES:DI, so ES goes back to this loader's
    # own page first, and the block is wiped before the
    # asking, so the answer is this mode's alone.
    mov cx, ax
    xor ax, ax
    mov es, ax
    mov di, 0x2200
    push cx
    mov cx, 128
    xor ax, ax
    rep stosw
    pop cx
    mov ax, 0x4F01
    mov di, 0x2200
    int 0x10
    cmp ax, 0x004F
    jne video_mode_loop
    # Its shape against the asking (the staged system's
    # header, read through its own segment, at the
    # offset the mark was found):
    push es
    mov ax, 0x2000
    mov es, ax
    mov di, [mb_off]
    mov dx, word ptr es:[di + 36]
    mov [ask_width], dx
    mov dx, word ptr es:[di + 40]
    mov [ask_height], dx
    mov dx, word ptr es:[di + 44]
    mov [ask_depth], dl
    pop es
    mov ax, [0x2200 + 18]
    cmp ax, [ask_width]
    jne video_mode_loop
    mov ax, [0x2200 + 20]
    cmp ax, [ask_height]
    jne video_mode_loop
    mov al, [0x2200 + 25]
    cmp al, [ask_depth]
    jne video_mode_loop
    # Attributes: supported (1) and a linear framebuffer
    # offered (128); memory model 6 (direct color).
    mov ax, [0x2200]
    test ax, 1
    jz video_mode_loop
    test ax, 128
    jz video_mode_loop
    cmp byte ptr [0x2200 + 27], 6
    jne video_mode_loop
    # A grant must carry its framebuffer: a block with
    # no address in it is an older firmware's shape,
    # which no one can draw on.
    cmp dword ptr [0x2200 + 40], 0
    je video_mode_loop
    # This is the mode. Set it, with its framebuffer.
    mov bx, [mode_try]
    or bx, 0x4000
    mov ax, 0x4F02
    int 0x10
    cmp ax, 0x004F
    jne video_out
    # And believe the set only when the firmware, asked
    # which mode now stands (AX=4F03), names this one.
    # A firmware that cannot answer the asking at all
    # is not held to it: the set's own success stands.
    mov ax, 0x4F03
    int 0x10
    cmp ax, 0x004F
    jne grant_record
    mov ax, bx
    and ax, 0x3FFF
    cmp ax, [mode_try]
    jne video_mode_loop
grant_record:
    # Record the grant.
    mov eax, dword ptr [0x2200 + 40]
    mov [fb_addr], eax
    # The pitch: the block's scan-line field; when it
    # stands at nothing, its linear scan-line field;
    # when both stand at nothing, the shape's own
    # reckoning — width by depth, in bytes.
    movzx eax, word ptr [0x2200 + 16]
    test eax, eax
    jnz pitch_recorded
    movzx eax, word ptr [0x2200 + 50]
    test eax, eax
    jnz pitch_recorded
    movzx eax, byte ptr [0x2200 + 25]
    shr eax, 3
    movzx edx, word ptr [0x2200 + 18]
    imul eax, edx
pitch_recorded:
    mov [fb_pitch], eax
    movzx eax, word ptr [0x2200 + 18]
    mov [fb_width], eax
    movzx eax, word ptr [0x2200 + 20]
    mov [fb_height], eax
    mov al, [0x2200 + 25]
    mov [fb_bpp], al
    mov al, [0x2200 + 32]
    mov [fb_rpos], al
    mov al, [0x2200 + 31]
    mov [fb_rsize], al
    mov al, [0x2200 + 34]
    mov [fb_gpos], al
    mov al, [0x2200 + 33]
    mov [fb_gsize], al
    mov al, [0x2200 + 36]
    mov [fb_bpos], al
    mov al, [0x2200 + 35]
    mov [fb_bsize], al
    mov dword ptr [video_ok], 1
video_out:
    xor ax, ax
    mov es, ax
    ret

# ----------------------------------------------------------------
# The failure words: plain, on the text screen, and stop.
fail_services:
    mov si, offset msg_services
    jmp fail_say
fail_disc:
    mov si, offset msg_disc
    jmp fail_say
fail_files:
    mov si, offset msg_files
    jmp fail_say
fail_lay:
    mov si, offset msg_lay
    jmp fail_say
fail_say:
    mov ax, 0xB800
    mov es, ax
    xor di, di
    mov ah, 0x07
fail_char:
    lodsb
    test al, al
    jz fail_stop
    stosw
    jmp fail_char
fail_stop:
    cli
    hlt
    jmp fail_stop

# ----------------------------------------------------------------
# 32-bit protected mode: lay the system, lay the modules,
# hand over.
    .code32
pm_entry:
    mov ax, 0x10
    mov ds, ax
    mov es, ax
    mov fs, ax
    mov gs, ax
    mov ss, ax
    mov esp, 0x1F000

    # The system's segments, from its ELF header at its
    # high home (0x400000 — Stone 84: the staged span
    # was carried up before the step, and the header is
    # read there): program headers at e_phoff (+28),
    # of e_phentsize (+42) bytes, e_phnum (+44) of them.
    # Each PT_LOAD (type 1): copy p_filesz (+16) bytes
    # from home + p_offset (+4) to p_paddr (+12), and
    # wipe the rest of p_memsz (+20).
    mov esi, 0x400000
    movzx ecx, word ptr [esi + 44]
    movzx eax, word ptr [esi + 42]
    mov edx, dword ptr [esi + 28]
    add edx, esi
ph_loop:
    test ecx, ecx
    jz ph_done
    cmp dword ptr [edx], 1
    jne ph_next
    push ecx
    push edx
    mov esi, 0x400000
    add esi, dword ptr [edx + 4]
    mov edi, dword ptr [edx + 12]
    mov ecx, dword ptr [edx + 16]
    rep movsb
    mov ecx, dword ptr [edx + 20]
    sub ecx, dword ptr [edx + 16]
    xor eax, eax
    rep stosb
    pop edx
    pop ecx
ph_next:
    movzx eax, word ptr [0x400000 + 42]
    add edx, eax
    dec ecx
    jmp ph_loop
ph_done:

    # The modules, in a row at 0x300000.
    mov esi, 0x10000
    mov edi, 0x300000
    mov ecx, [settings_len]
    rep movsb
    mov esi, 0x10800
    mov ecx, [feather_len]
    rep movsb
    mov esi, 0x12000
    mov ecx, [paint_len]
    rep movsb
    mov esi, 0x14000
    mov ecx, [calc_len]
    rep movsb
    mov esi, 0x18000
    mov ecx, [face_len]
    rep movsb
    mov esi, 0x1A000
    mov ecx, [chirpy_len]
    rep movsb
    # The two berths (Stone 103) need no copy here:
    # they were carried straight into the row, window
    # by window, in the real-mode walk above, and stand
    # in the row just past where this copy ends.

    # Hand over.
    mov eax, dword ptr [0x400000 + 24]   # the entry, at the high home
    mov ebx, 0x4000
    mov ecx, 0x2BADB002
    xchg eax, ecx
    jmp ecx

# ----------------------------------------------------------------
# The gate's table.
    .align 8
gdt:
    .quad 0
    .quad 0x00CF9A000000FFFF   # code: flat, 32-bit
    .quad 0x00CF92000000FFFF   # data: flat
gdtr:
    .word 23
    .long gdt

# The disc address packet.
    .align 4
dap:
    .byte 16
    .byte 0
dap_count:
    .word 0
dap_buf_off:
    .word 0
dap_buf_seg:
    .word 0
dap_lba:
    .quad 0

# The doorman's own keeping.
bootdrive:
    .byte 0
# The device's sector measure (Stone 17): how many
# device sectors make one ISO sector (1 on a CD, 4 on
# a hard disc or a stick), and the shift that reckons
# an ISO sector address into a device address.
sec_mult:
    .word 1
sec_shift:
    .byte 0
    .align 4
# The image's beginning on this device, in device
# sectors (Stone 50): 0 unless the hard-disc road read
# a master boot record naming another beginning, at
# the door above.
img_base:
    .long 0
# The translated packet, kept whole for the askings
# again (Stone 82), and how many askings remain.
again_lba:
    .long 0
again_count:
    .word 0
again_buf_off:
    .word 0
again_buf_seg:
    .word 0
again_left:
    .word 0
drvparams:
    .fill 64, 1, 0
    .align 4
dir_lba:
    .long 0
dir_len:
    .long 0
found_len:
    .long 0
want_name:
    .word 0
scan_lba:
    .long 0
scan_left:
    .long 0
stage_lba:
    .long 0
stage_seg:
    .word 0
stage_off:
    .word 0
stage_left:
    .long 0
sys_lba:
    .long 0
sys_tail:
    .long 0
kernel_len:
    .long 0
# The windowed staging's reckoning (Stone 84): the
# span to carry up, and how much of it has gone.
sys_span:
    .long 0
sys_off:
    .long 0
settings_len:
    .long 0
feather_len:
    .long 0
paint_len:
    .long 0
calc_len:
    .long 0
face_len:
    .long 0
chirpy_len:
    .long 0
# The desktop picture's keeping (Stone 84): where it
# stands on the disc, how long it is, and how much of
# it has been carried up.
pic_lba:
    .long 0
pic_len:
    .long 0
pic_off:
    .long 0
# The two berths' keeping (Stone 103): where each
# stands on the disc, how long it is (nothing when the
# berth stands empty), how much of it has been carried
# up, and the place in the modules' row it is carried
# to.
picf_lba:
    .long 0
picf_len:
    .long 0
picf_off:
    .long 0
picf_dest:
    .long 0
tunf_lba:
    .long 0
tunf_len:
    .long 0
tunf_off:
    .long 0
tunf_dest:
    .long 0
# The bounce's keeping (Stone 84): the move's source,
# destination, length in bytes, and count in words.
bounce_src:
    .long 0
bounce_dest:
    .long 0
bounce_len:
    .long 0
bounce_words:
    .word 0
# The block move's table: six descriptors, laid by
# bounce_move each time it is called.
    .align 8
bounce_gdt:
    .fill 48, 1, 0
mmap_count:
    .long 0
mem_upper_kb:
    .word 0
want_video:
    .long 0
video_ok:
    .long 0
mode_ptr_off:
    .word 0
mode_ptr_seg:
    .word 0
mode_try:
    .word 0
mb_off:
    .word 0
ask_width:
    .word 0
ask_height:
    .word 0
walk_left:
    .word 0
fb_addr:
    .long 0
fb_pitch:
    .long 0
fb_width:
    .long 0
fb_height:
    .long 0
fb_bpp:
    .byte 0
fb_rpos:
    .byte 0
fb_rsize:
    .byte 0
fb_gpos:
    .byte 0
fb_gsize:
    .byte 0
fb_bpos:
    .byte 0
fb_bsize:
    .byte 0
ask_depth:
    .byte 0

name_boot:
    .asciz "BOOT"
name_kernel:
    .asciz "CARDNULL.ELF"
name_settings:
    .asciz "SETTINGS.BIN"
name_feather:
    .asciz "FEATHER.FEA"
name_paint:
    .asciz "PAINT.FEA"
name_calc:
    .asciz "CALC.FEA"
name_face:
    .asciz "FACE.FEA"
name_deskpic:
    .asciz "DESKPIC.BIN"
name_chirpy:
    .asciz "CHIRPY.FEA"
name_pictures:
    .asciz "PICTURES.FEA"
name_tunes:
    .asciz "TUNES.FEA"

msg_services:
    .asciz "Cardnull could not start: this machine's disc services are not the extended kind it needs."
msg_disc:
    .asciz "Cardnull could not start: the disc could not be read as its own."
msg_files:
    .asciz "Cardnull could not start: the disc does not carry the system whole."
msg_lay:
    .asciz "Cardnull could not start: the system could not be laid in this machine's memory."
