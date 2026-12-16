# Cardnull OS 2

**The operating system of [Cardnull](https://cardnull.com), written in
[Nifla](https://github.com/jesuslovestyler/Nifla) — public domain at every
layer: the language and the system together.**

Cardnull OS 2 is a Christian operating system, built from scratch in Nifla,
Cardnull's own public-domain programming language. Nothing underneath it is
borrowed: no licensed kernel, no licensed language, no runtime carrying
someone else's terms. What is here is given away, free for anyone to read,
learn from, copy, and build on, forever.

It is the successor to the [first Cardnull OS](https://github.com/jesuslovestyler/Cardnull-OS),
which was written in Swift, reached a complete desktop (milestones M1–M38),
and was retired on November 14, 2026 so that this one could be built in
Cardnull's own language instead. The first system's work is not lost — its
lessons are this one's blueprint — and its repository stands as the
permanent public-domain record of it.

Founded November 15, 2026, by Tyler Austin James Kovalevich, in
Washington, North Carolina.

> *Unless Yahweh builds the house, they labor in vain who build it.*
> — Psalm 127:1 (World English Bible)

## Building

The compiler belongs to the language, not to this repository: you need a
checkout of [Nifla](https://github.com/jesuslovestyler/Nifla) beside this
one. By default the build looks for it at `~/workspace/nifla-repo`; set
`NIFLA_REPO` to point somewhere else.

```
./build.sh            # makes build/cardnull.elf, build/welcome.feather
                      # and build/paint.feather (the feathers with
                      # their cards, by the compiler's feather mode),
                      # and the disc's one small module
                      # (build/settings.bin)
```

The result is a bare-metal program: it boots on its own, with no operating
system underneath. The proofs boot it in QEMU with no display and read the
emulated screen's memory back through the QEMU monitor — the same bench
pattern the Nifla language's own bare-metal proofs use:

```
./prove-stone1.sh     # one script per stone; each prints PASS or FAIL
```

QEMU is the bench's extracted QEMU 10 (`~/qemu10-root`) when present; set
`QEMU` to a plain `qemu-system-x86_64` command line if yours is installed.

To build the bootable witness disc (see "The witness disc" below):

```
./build-iso.sh        # makes dist/cardnull-os-2.iso
./prove-iso.sh        # boots the ISO itself, three ways, and reads the screens
./prove-nowitness.sh  # boots the disc and the stick with NO input at all,
                      # and watches the face paint (the witness fix)
./prove-featherpaint.sh  # receives the feather and DECODES its painted
                      # window letter by letter (the feather paint fix)
./prove-featherstart.sh  # boots with NO input and DECODES the word
                      # "feather" wherever the startup view shows it
                      # (the feather start fix)
./prove-pointertrail.sh  # drags the pointer across the desktop and
                      # requires the desktop pixel for pixel as it was
                      # (the pointer trail fix)
./prove-stone19.sh    # opens the files window on a prepared disk and
                      # DECODES its list letter by letter (Stone 19)
./prove-stone20.sh    # opens the settings window, CLICKS its choices,
                      # and reads them back from the disk's card after
                      # a re-boot (Stone 20)
./prove-stone21.sh    # opens the editor window, TYPES a note in it,
                      # changes it, and reads the changed words back
                      # from the disk's CNN3 store (Stone 21)
./prove-stone22.sh    # DRAGS the files window by its title bar to a
                      # new place, DECODES it there, checks the ground
                      # it left, and clicks a note's row in the
                      # dragged window (Stone 22)
./prove-stone24.sh    # opens the paint feather by its word, DRAWS
                      # with the pointer in its canvas, changes color
                      # at its swatches, and CLEARS the canvas —
                      # every mark read back as pixels (Stone 24)
./prove-stone25.sh    # keeps a note, chooses Rest (by the menu and
                      # by the word), SHUTS DOWN — the machine
                      # actually powers off under QEMU — and, in a
                      # second boot, RESTARTS: the desktop falls
                      # and rises a second time in the same run,
                      # and the kept note is read back after it
                      # (Stone 25)
./prove-stone26.sh    # DRAWS in the paint feather on a keeping
                      # disk, reads the picture store's own
                      # bytes off the disk, then REBOOTS on the
                      # same disk: the files window lists the
                      # picture beside a note, and opening it
                      # there shows the drawing again, its
                      # cells decoded back (Stone 26)
./prove-stone27.sh    # prepares a disk with three known
                      # notes, CANCELS a letting go twice in
                      # the files window (the note stands
                      # whole), lets one note go there and
                      # one in the editor, reads the CNN3
                      # store's own bytes (one note whole,
                      # the let-go sectors wiped), REBOOTS
                      # and finds only the remaining note —
                      # and lets a sitting's note go with no
                      # disk fitted at all (Stone 27)
./prove-stone28.sh    # opens the settings window on an
                      # old-shape card, CLICKS 'Large',
                      # DECODES the whole desktop at the
                      # large size (the bar standing 24
                      # pixels tall), DRAGS a window and
                      # clicks a choice at that size,
                      # REBOOTS on the same disk and finds
                      # large print standing from the card,
                      # and proves an old-shape card and a
                      # sitting with no disk (Stone 28)
./prove-stone29.sh    # opens the verse window by its word
                      # and from the bar's menu, DECODES the
                      # day's verse letter by letter at the
                      # usual size and at large print, and
                      # closes it by Escape and by its close
                      # mark (Stone 29)
./prove-stone30.sh    # opens the calculator window by its
                      # word and from the bar's menu, presses
                      # its painted keys with the pointer and
                      # DECODES the sum's line off the
                      # feather's cells after each press —
                      # one of each working, a sum below
                      # nothing, the remainder named, a
                      # clear, and a sharing out by 0
                      # answered in plain words (Stone 30)
./prove-stone31.sh    # opens the help window by its
                      # word and from the bar's menu,
                      # DECODES every page of its plain
                      # help words letter by letter at the
                      # usual size and at large print,
                      # turning its pages by its foot and
                      # by the arrow keys (Stone 31)
./prove-stone32.sh    # boots with a modern (xHCI) USB
                      # controller and a keyboard on it:
                      # the ready word stands for the
                      # modern road, shifted letters and
                      # Caps Lock type on it, and the
                      # 'usb' word's own count for that
                      # road proves it carried the keys;
                      # then the controller with no
                      # keyboard, and no controller at
                      # all, unbothered (Stone 32)
./prove-stone33.sh    # boots the glass face: the bar
                      # at the screen's foot with its
                      # sheen bands, the round start
                      # button's pixel-drawn cardinal
                      # proven in its own colors and
                      # shape, the menu risen from the
                      # button with its nine choices
                      # decoded letter by letter, a
                      # glass window dragged by its
                      # title bar with its vacated
                      # ground whole, the pointer
                      # leaving the glass desktop
                      # pixel-for-pixel as it found it,
                      # and Rest opened from the menu —
                      # at the usual size, and again at
                      # large print from a card that
                      # carries it (Stone 33)
./build-stick.sh      # makes dist/cardnull-stick.img (Stone 17)
```

## The stones

The system is built stone by stone, in order. Each stone is proven on the
bench before the next begins, and its honest limits are written down here.

### Founding (November 15, 2026)

This repository, the license, the build, and the proof bench. No system
code yet — the first stone is the first boot.

### Stone 1 — First boot

The seed kernel (`src/cardnull.nifla`) boots on its own, greets the
person in plain words — "Cardnull", a welcome, and the machine's memory
reported plainly from the loader's memory map — and then stays alive,
sleeping between timer ticks. Proven by `prove-stone1.sh`: booted
headless with 96 MiB, the screen read back the greeting and the figure
100,137,984 bytes (95 megabytes), the usable sum for that machine.

Honest limits: the greeting is three lines and the machine then simply
waits — it cannot hear the keyboard yet (Stone 2), has no face (Stone 3),
and the clock the tick makes possible is not shown yet. The memory
figure is the loader map's usable sum, which is always a little less
than the machine's whole memory; the firmware's reserved stretches are
not counted, and nothing here manages memory beyond reading the map.

### Stone 2 — Ears

The keyboard is heard. A typing line lives on the screen's last row:
letters echo as they are typed, Backspace un-types, and Enter offers
the word to a small command loop that answers in plain words — `hello`
(a greeting back), `time` (the seconds since the machine woke, from
the timer tick), `memory` (the memory figure), and `clear` (the screen
is wiped). Any other word is answered kindly: "I don't know that word
yet. Try hello, time, memory, or clear." Proven by `prove-stone2.sh`:
it types "hellx", erases the x, finishes "hello", and reads every
answer back off the emulated screen, including that the machine still
answers after a clear.

Honest limits: the machine knows only single lowercase words — no
capital letters (there is no shift state yet), no digits in words, and
no commands with parts. Answers appear where the screen's writing
cursor stands and scroll as they accumulate; after `clear`, the
greeting is gone until the next boot and later answers appear wherever
that cursor had reached. The face (Stone 3) gives answers a proper
home. Keystrokes are gathered in a 48-number buffer; a longer word is
simply not gathered further. (`prove-stone2.sh` describes this
pre-face screen; from Stone 3 on, its command checks live on in the
later proofs, against the faced screen.)

### Stone 3 — A face

The desktop. The system's own screen library (`src/screenlib.nifla`,
joined as a prelude) paints a top bar — "Cardnull" at the left and a
live clock at the right, white on blue — and a welcome panel in the
middle, black on light gray, saying what this is, that it is public
domain and free for everyone, and carrying the founding verse
(Psalm 127:1). Answers now have their own region of the screen and
scroll within it; the typing line still works at the bottom with the
same four words, and `clear` now restores the whole face and empties
the answers. Proven by `prove-stone3.sh`: full-screen readback
verified the bar and panel text, their color bytes (31 and 112), and
the clock advancing between two readings (00:00:00 → 00:00:02), and
the commands answering in their region.

Honest limits: the clock counts from the moment the machine woke —
it is an honest count of uptime, not the world's time; nothing reads
a real-time clock yet, and Stone 4's time choice shifts the
shown hour without changing that. The face is drawn in the text
screen's sixteen colors, one panel, no windows, no mouse. The panel
and bar are repainted only when drawn; a feather or a stray writer
could paint over them, and nothing yet defends the arrangement
except the system's own manners.

### Stone 4 — The clock's time choice

The clock's hour offset is a choice made in plain words: `eastern`
(the system's home time, five hours behind the world's standard) and
`utc` (the world's standard time itself). What the choice starts
from is carried by the system disc itself: a small settings module
rides beside the system (the letters C and N, then one byte holding
the offset with 64 added), the bootloader brings it with the system
at boot, and the bar's clock applies it. The disc as built carries
Eastern; a disc carrying no choice also starts on Eastern — the
first Cardnull OS taught this lesson on real hardware, where its
clock quietly showed the world's standard hour as if it were local,
and this system was designed so as never to repeat it. The words
`eastern` and `utc` change the choice for the session, and the
machine says exactly how long that lasts: until the machine is
turned off.

Proven by `prove-stone4.sh`, three boots with the modules a
bootloader brings (QEMU's `-initrd` is the bench form of the same
handoff): a disc carrying the world's time comes up at hour 00 on
its own and `eastern` moves it to 19; a disc carrying Eastern comes
up at 19 and `utc` moves it to 00; and with no modules at all, the
clock starts on Eastern and `feather` is answered plainly.

How this stone came to its present shape, recorded honestly: it was
first built and proven earlier the same day (November 15, 2026)
with the choice kept on an attached disk, read back at every boot —
that build stands in this repository's history (commit `b20761e`).
Tyler then corrected the shape the same morning: the system ships
as **one disc and nothing else** — "we should've built the iso from
day one like the first OS" — and a read-only disc cannot remember
across reboots. So the disk arrangement was retired before it ever
shipped, and the choice was re-pointed to the disc itself, as
above. What the correction cost, stated plainly: **the choice is
no longer remembered across reboots.** To start on a different
time, the disc itself must be laid with that choice in its
settings; within a session, the words still change it.

Honest limits, stated exactly: there is still no reading of the
world's clock — the count is the time since the machine woke, and
the offset shifts only the hour the face shows, the way setting a
clock does; nothing here knows the date or the world's present hour.
The settings are in the system's own small form (the letters C and
N and one byte), not in any standard format another system would
read. And because the loader leaves its module table in low memory
that the system's heap also grows into, the system lifts everything
it needs out of the modules in its first breath, before anything
else is allocated — see the builder note below.

### Stone 5 — First guest

A guest comes to visit. The welcome guest (`src/welcome-guest.nifla`)
is a second program, written in Nifla and built for the guest
doorstep at 2 MiB; it rides the disc as a module, and its card —
its length and its FNV-1a checksum — rides as a small module of its
own. At boot the system lifts both into its own keeping. The new
word `guest` then receives it: the system reckons the lifted
image's checksum with its own hand, and only if it matches the
card does it lay the image at the doorstep and call it. The guest
paints its own panel inside the desktop — rows 15–19, in its own
color, white on green — with its name and two plain lines, returns
the number it was handed, doubled, and goes home; the system notes
the visit in its own line below the panel and carries on. A guest
whose bytes do not match its card is refused in plain words ("The
guest on this disc is not whole, so it was not let in") and never
runs. Proven by `prove-stone5.sh`: one boot shows, in order down
the screen, the desktop, the guest's panel in its color, and the
system's continuation line; a second boot, with one byte of the
guest flipped, shows the refusal, no trace of the guest or its
color anywhere, and the desktop unharmed. (The door was first
proven earlier the same day with the guest staged from a scratch
disk; Tyler's one-disc correction re-pointed it to the disc before
this stone was committed, and it was re-proven in its shipped
shape, as above.)

Honest limits: the guest door's honesty is the language's Stone 17
honesty, unchanged — there is no isolation yet: host and guest
share one privilege level and one memory, the checksum proves the
bytes match the card and nothing more (it is not a signature), and
a guest that faults stops the whole machine. The guest's panel is
a visit, not a fixture: later answers may write over the rows it
painted. The guest writes its lines letter by letter with the
floor, for the reason in the builder note below. And the layout
carries one plain assumption: a guest image is never as small as
the 512-byte settings or the 32-byte card, so a module of exactly
the card's promised length can only be the image.

*A note on this section's words (November 15, 2026): the
programs this section calls guests are called feathers
now — see the rename note at the end of Stone 10's
section. The section above keeps the words of its
morning, as the record of it.*

### Stone 6 — Ears on the USB road

A second road for typing. `src/usbkey.nifla` is a USB host
driver written in Nifla: it finds the machine's UHCI controller
on the PCI bus (the USB 1.1 companion road), raises it — the
reset sequence, a frame list and two queue heads laid in a desk
of bytes the main body hands it, the port reset in the first
Cardnull OS's own measures — and wakes what stands on a port in
plain USB words: its description read, an address given, its
arrangement read descriptor by descriptor until a boot
keyboard's interface is found by its declared numbers, the
arrangement set, the keyboard set to its boot manner, and its
report door armed. The main loop then polls that door whenever
the PS/2 road is quiet, reads each report for the presses that
are new in it, and turns HID usages into the same make codes
the PS/2 road speaks — so both roads feed the one typing line,
and neither disables the other. When a keyboard is ready the
desktop says so at boot ("A USB keyboard is ready."), and the
new word `usb` reports the road's standing, with its own count
of the keys it has brought.

Proven by `prove-stone6.sh`, three boots, all PASS: with a
controller and a USB keyboard, the ready word stands on the
desktop, `hello` is answered, and the `usb` word's count reads
10 — the ten presses of the two typed words and their Enters,
carried by the USB road itself (the count is the road's own;
the PS/2 road cannot raise it). With a controller but no
keyboard, and with no controller at all, the desktop comes up
unbothered, the PS/2 road answers as always, and `usb` answers
plainly that no USB keyboard is plugged in. The full earlier
proof set (Stones 3, 4, 5 and the ISO proof) passes unchanged
on the same build.

**Which USB this covers, plainly:** the proof covers the UHCI
companion road (USB 1.1) — in UTM, that is the **USB 2.0**
arrangement, whose keyboards stand on UHCI companions; turn
USB Support **on** and choose the USB 2.0 form if the machine
offers the choice. The USB 3.0 arrangement (an xHCI
controller) is **not** covered by this stone, and neither is a
standalone EHCI controller; on those, this system would find
no controller it speaks and the PS/2 road would carry typing
alone. Honest limits: the USB road's letters arrive unshifted
(no capitals yet — its table covers the letters, Enter,
Backspace, and Space, the words the desktop speaks today); one
keyboard is woken, the first found; and the driver polls its
door rather than taking interrupts. Two of the language's own
bounds were met and honored on the way: a call hands at most
six words' worth of values, so two of the driver's layings are
done in two calls each; and the driver's signatures carry
Stone 18 kind marks, so the shapes its floor desks are handed
are known from the start.

*A later word (November 16, 2026): the USB 3.0
arrangement named above as not covered by this stone
is covered now — Stone 32 adds the xHCI road beside
this one, in its own library, feeding the same typing
line. This section's words stand as the record of
Stone 6; the coverage as it now stands is told in
Stone 32's section.*

### Stone 7 — A true clock

The bar's clock stops counting from waking and tells the
world's time. At boot the system reads the machine's own
clock — the CMOS real-time clock every PC keeps — through
`src/rtclock.nifla`: the update-in-progress flag waited out,
the reading taken twice and required to agree, and the
clock's own status word honored, so its numbers are read
right whether they are spelled in packed decimal or plain
binary, and whether its hours run to 24 or to 12. The
reading becomes a count of seconds; the loop carries it
forward by the machine's own tick, and the disc's time
choice (Stone 4) is applied on top, as it always was. The
bar now shows the date in plain words beside the time —
"Sunday, November 15, 2026" — and the word `time` answers
with the real moment in words, the waking count still told
beneath it. Dates are reckoned with the civil calendar
arithmetic (days from a date and back, leap years and all),
so an offset that carries the moment over midnight carries
the date with it, in either direction.

Proven by `prove-stone7.sh`, three boots with the bench
clock pinned to known instants, all PASS: 14:32 UTC on
November 15, 2026 with the Eastern choice shows 09:32 on
Sunday, November 15 (and `time` tells the same in words);
02:00 UTC on November 16 with Eastern shows 21:00 on
Sunday, November 15 — the date carried back over midnight;
and 23:59:50 UTC with the world's choice rolls forward on
its own to Monday, November 16 at 00:00. Because the clock
is now real, the older proofs that reckon hours from the
time choice pin the bench clock (`RTC_BASE` in
`tools/launch.sh`; the ISO proof pins its own), and the
whole earlier proof set passes unchanged against it.

**The standing assumption, said out loud:** the machine's
clock is taken to hold **the world's standard time (UTC)** —
what QEMU and UTM set by default — and the time choice is
applied on top. On a machine whose clock instead held its
local time, the shown hour would stand off by the choice's
hours; if Tyler's witness on his own machine shows that,
the semantics get adjusted then, in the open. Honest
limits: the year is read as this century (the clock's
two-figure year, 2000 + it); the reading is taken once at
boot and carried by the tick, so a machine left running
for very long could drift from the clock it read; and if
no true reading can be had at boot, the bar quietly keeps
the honest count since waking, as it did before this
stone, and shows no date.

### Stone 8 — Remembers for real

The system can remember. When a hard disk is fitted, the
desktop offers it in plain words at boot ("A hard disk is
here. Type setup to let it remember your choices."), and
the word `setup` opens a typed gate — the first Cardnull
OS's W3 lesson kept: never a bare dead end, never a silent
format. The gate asks, "This will clear everything on the
disk. Type yes to go on," and only the exact word `yes`
begins: the disk's first sixty-four sectors (where a disk's
own name and arrangement live) are wiped, and the system's
card is written last and read back before the system calls
it done. Anything else at the gate leaves the disk exactly
as it was. From then on the disk keeps the settings — the
time choice first — on its card (sector 8: the letters C
and N and the choice byte, the shape the founding day's
first disk keeping was proven with), read at every boot in
preference to the disc's settings module; `eastern` and
`utc` write the new choice back and say so ("The disk will
remember it"), and with no disk keeping them they keep
their session-only wording, which is true there. The
language's `disksectors()` fresh-boot blindness is worked
around in the open, as before: the drive is selected first
(`src/diskkeep.nifla`'s small floor piece), then asked.

Proven by `prove-stone8.sh`, five boots, all PASS: one
blank disk lives three lives — offered, gated, given over,
`utc` kept (hour 00); booted again it overrules the disc's
Eastern and comes up at 00, and `eastern` is kept in turn;
a third boot comes up at 19, the write-back persisted both
ways. A second disk, offered and gated but answered `no`,
is byte-for-byte the image it was before (checked by hash).
With no disk at all, the disc's choice rules, no offer
stands, and `setup` answers plainly that there is no hard
disk here. The whole earlier proof set passes unchanged —
every earlier boot attaches no disk, which is itself the
no-disk case.

**Tyler's UTM arrangement for this stone:** alongside the
ISO (CD/DVD, as before), attach **one small blank disk
image as an IDE hard disk** — a few megabytes is plenty;
the system speaks to the master disk on the first IDE
channel. The desktop will offer it; type `setup`, then
`yes` at the gate, and from that boot on the machine
remembers its time choice across restarts. Honest limits:
only the time choice is kept so far (the card has room to
grow); the disk the system speaks to is an ATA (IDE) disk
— a disk attached as NVMe or virtio would not be seen by
this stone; and setup's clearing is the disk's first
sixty-four sectors plus the card — the disk is given over
wholly in intent and in its arrangement, though the system
does not scrub every sector of a large disk.

### Stone 9 — A face with light

The desktop leaves the text screen. The kernel now asks
its loader for a picture screen — 1024×768, thirty-two
bits a pixel (the asking is a compiler addition, recorded
in the Nifla repository: `niflac --bare --video` lays the
request in the kernel's multiboot header) — and when the
loader grants it, the desktop is **drawn**: the blue bar
with its title, date, and clock; the light-gray welcome
panel with its words; the invitation; the answers; the
typing line — all as light, in a hand-drawn 8×8 bitmap
font defined in `src/font.nifla` (ours, public domain,
drawn at twice size in 16-pixel letter cells) by the
drawing library `src/pixface.nifla`. The layout is the
text face's own, reckoned onto whatever grid the granted
screen makes, so the same desktop is drawn larger or
smaller on another screen. Answers wrap at the narrower
grid and scroll as before; the clock is drawn afresh each
second, as before.

Requested and granted, stated honestly: on the bench,
GRUB grants **exactly what was asked** — 1024×768×32,
its framebuffer standing at 0xFD000000, above the first
gigabyte the boot stub maps, so the kernel lays one more
page directory of its own to reach it. The colors are
composed from the field places the loader's answer names,
not assumed. QEMU's own `-kernel` loader grants no
picture at all — which is what the fallback is for.

**The fallback:** when no picture screen is granted, or
the grant is not of a shape this face can draw on (a
direct-color screen, thirty-two bits a pixel, its whole
address under four billion, at least 768×256), the system
does not halt or sit black: the text face — the system's
first face, unchanged — carries the desktop, and its
first answer line says so in plain words: "No picture
screen was granted, so this face stays in words."
`build.sh` also builds the kernel once without the asking
(`build/cardnull-text.elf`), and the disc laid down with
it proves the fallback exactly.

**The guest's visit in light:** the guest still paints a
text screen's cells — but on a machine showing a picture,
the text screen's memory is not a screen, and its cells
cannot be read back from it (measured on the bench: the
painting reads back as one repeated byte, lost among the
picture screen's own workings). So the door changed,
slightly and in the open: the host now tells the guest
which screen to paint, in a word laid at the top of the
guest's doorstep — the text screen's own address on a
text machine (the visit exactly as it always was), or the
address of a block of cells the host keeps, on a picture
machine. The host then draws those cells as light, in the
colors the guest itself chose. The guest's card, check,
and refusals are untouched.

**And the EFI door is healed.** The framebuffer kernel
is what the UEFI handoff needed: the hybrid disc (an EFI
system partition beside the BIOS boot image, GRUB at both
doors) now boots under OVMF to the same drawn desktop,
and the guest visits through that door too. One bench
finding rides with it: the EFI partition must be formed
as mtools forms a small image by default (FAT12) — a
partition forced to FAT32 at that size was measured to be
one the firmware would not boot. Tyler's UTM machine may
now keep its UEFI firmware.

Proven by `prove-stone9.sh`, four boots of ISO files:
the shipped disc through the BIOS door (the drawn
desktop, the typing echo, an answer in light, the drawn
clock's hand moving between two dumps, the guest's green
panel and white letters); a tampered-guest disc (the
refusal drawn, no green anywhere); the no-asking disc
(the text face and its plain-words line); and the shipped
disc through the EFI door, the same checks as the first
boot. The full earlier proof set still passes —
`prove-iso.sh` now reads the disc's words through the
same kernel's fallback text face on identical disc
layouts, as its header says.

Honest limits: no mouse yet; one resolution is asked
for, and another grant is drawn as it comes, but the
asking is fixed at 1024×768×32; the guest's cells are
composited once, when the visit ends — a guest that
painted and repainted would be shown only as it left
things; and the EFI door's loader is still GRUB — its
own replacement is future work, as the BIOS door's is
Stone 11's.

### Stone 10 — Guests that can be handed things

This stone set out to repair the language: the founding
morning's bench notes (kept in "Notes for builders"
below) recorded that a floor block in a guest program,
handed a piece of text or a block of bytes, was given a
desk whose length read as zero — which is why the
welcome guest painted its letters one by one as
immediate values. Measured again at this stone, shape
by shape, **the record did not hold**: a guest's floor
blocks receive handed text and bytes whole — pointer,
length, and letters — for a literal and a block handed
in the main body, for a function's own handed words
passed onward to its floor, for joined and returned
text, and for text handed with numbers to a small
painter, which wrote the line it was handed onto the
host's screen. The assembly the compiler writes for
the handing is the same for a guest as for a host. The
one refusal in the neighborhood — a library whose floor
tools' shapes no call has pinned — falls on host builds
identically, and is the checker's shape reckoning, not
a guest's wound (marks of kind, the language's Stone
18, are its standing cure, and the system's own
libraries carry them where they need them).

So the language needed no change, and none was made.
The full language suites were re-run and stand at their
Stone 18 counts (interpreted 39/39, compiled 112/112,
voice 6/6, self-hosted 39/39, the bare proofs all PASS),
and the verification itself now stands as a proof in
the language's repository (`run-bare-guest-desk.sh`),
so the claim is checkable rather than remembered.

What changed here is the guest: `src/welcome-guest.nifla`
is written plainly now — two small tools handed the
guest's words as text paint its panel and its three
lines, at the screen the doorstep word names (Stone 9).
Its header tells the story, and the founding note in
"Notes for builders" carries this correction beside it,
as corrections are kept in this house: in the open,
dated, next to the words they correct.

Proven by the shipped proofs that cover the guest —
`prove-stone5.sh` (the visit and the tamper refusal),
`prove-iso.sh`, and `prove-stone9.sh` (the visit drawn
in light, at both doors) — all PASS with the guest in
its new shape.

**The rename (November 15, 2026).** Later on the
founding day Tyler restored the name these programs
were always meant to carry: *"Can you name them
feathers instead? Just name them feathers because
that was the original plan of Cardinal OS."* Feathers
are Cardnull's programs, written in Nifla — the
original Cardinal OS plan's name for its programs,
kept from the first Cardnull OS, whose programs were
plain-text feathers with their cards. So the word is
feather now, everywhere the person at the screen
reads: the command is `feather` (the old word `guest`
answers in plain words, "Programs are called feathers
here — type feather."), the window is the feather's,
the messages speak of the feather, and the sources
and the disc follow — `src/welcome-feather.nifla`,
`src/featherdoor.nifla`, and the module `feather.bin`
on the disc, checked against the feather's card as
before. The sections above (Stones 5 and 10, and the
ladder's history between them) keep the words of
their morning; everything that speaks of the system
as it now stands speaks of feathers. One layer
deliberately keeps the old word: Nifla's own
language-level words for this door — `callguest`,
`guestvalue`, `guestgive`, and the `--guest` building
flag — are the language's plumbing, not the system's
names, and they stay unchanged underneath, as does
the language repository's own proof of the doorstep
(`run-bare-guest-desk.sh` there).

### Stone 11 — Our own doorman

The BIOS door is Cardnull's own now. `boot/cardnull-boot.asm`
is a bootloader written for this repository (assembly,
public domain like everything here): one stage of some
1,950 bytes that the El Torito catalog lays at the
doorstep whole. It checks the machine's extended disc
services, walks the disc's own ISO9660 tree to find
`/boot/cardnull.elf` and the three modules, stages them
in low memory, gathers the machine's memory map in
multiboot shape, and — when the system's header asks
for a picture — finds and sets the VESA mode that
matches the asking and records the grant. Then it steps
into protected mode, lays the system's ELF segments and
the modules where the multiboot word expects them, and
hands over exactly as GRUB did: the magic in EAX, the
information (flags, memory, the module table, the map,
and the framebuffer fields when granted) at 0x4000, the
entry from the system's own header. When something is
missing it says so in plain words on the text screen —
"Cardnull could not start: …" — and halts; it never
guesses.

What stands at each door after this stone, plainly:
**the BIOS door is Cardnull's own bootloader; the EFI
door is still GRUB** (its own replacement is a future
stone). GRUB's BIOS image is gone from the disc — the
El Torito catalog's BIOS image is `/boot/boot.img`, this
loader and nothing else. One bench finding rides with
the EFI door: its GRUB resolves its root to the disc
itself, so it reads its seven lines of directions from
the disc's own `/boot/grub/grub.cfg`; that text file
stands on the disc for it, and a copy rides in the EFI
partition as well. It is directions, not a piece of
GRUB, and the BIOS door never touches it.

Two wounds from the building are recorded because they
are the kind that bite quietly. The loader first wrote
the module count and table address at offsets +28 and
+32 in the boot information, where the system reads
them at +20 and +24: the
system came up but read no modules at all — the disc's
time choice silently became the built-in default, and
there was "no guest on this disc". And the modules'
first staging addresses (0x50000 and upward) sat inside
the system's own stage — the system is some 123 KiB, so
its stage reaches past 0x5E000 — and each module's
sector read splashed 2,048 bytes over the staged
system's tail. The text face survived it by luck (the
splashed bytes are largely the system's own, from
nearby in the disc's stream); the drawn face did not —
its font and layout code stands in that tail, and the
machine fell executing the settings module's letters.
The stages now stand at 0x60000 and upward, above the
system's stage, and the staged bytes were verified
against the file byte for byte on the bench.

Proven by booting the finished ISO itself:
`prove-iso.sh` (the text face through our loader —
desktop, the disc's carried time choice, the guest's
visit, the world's-time variant, the tamper refusal)
and `prove-stone9.sh` (the drawn desktop through our
loader with the picture the loader itself granted, the
refusal drawn in light, the text fallback, and the EFI
door's boot unchanged) — all PASS, and the whole
earlier set (Stones 3–8) still passes with them.

Honest limits: the loader speaks the BIOS's extended
disc services and ISO9660 only, and loads the four
files it knows by name from `/boot`; the picture grant
is VESA VBE on the BIOS door — a machine whose BIOS
offers no matching mode gets the text face, said in
plain words, exactly as before. The EFI door's own
Cardnull loader is future work.

### Stone 12 — Real typing

The typing line learns the whole board. The shift keys
and Caps Lock speak on **both** roads: the roads share
one key numbering, so one shift standing in the main
body serves both — the PS/2 road's own numbers for its
shifts (42 and 54 down, 170 and 182 up, 58 for Caps
Lock's press) are the numbers the USB road now speaks
too, its reports' modifier byte turned into those same
numbers when the standing changes (`src/usbkey.nifla`),
and its Caps Lock usage translated like any other key.
When a key is pressed, its standing is resolved at that
moment — the shift keys, with Caps Lock folded in for
the letters alone — and kept beside the key, so the
line is always rebuilt exactly as it was typed: a shift
taken later never rewrites a letter already standing.
The letter table (`charFor` in the main body) now knows
the figures and their shifted marks and the marks
between the letters, as well as the capitals; the pixel
face's font has carried every one of those shapes since
Stone 9.

And a typed line may hold more than one word now. Its
**first word is its command word**, answered exactly as
a one-word line always was — the single-word commands
behave byte-identically, the setup gate included: the
gate still asks for the exact word `yes` as the whole
line, and a line of `yes` followed by anything is not
the gate's word. The rest of the line is kept whole in
the main body's keeping (`linerest`), as handed text
for the words that want it — Stone 15's notes are the
first taker.

Proven by `prove-stone12.sh`, two boots: on the PS/2
road, a shifted sentence ("Hello Cardnull") read back
off the typing line exactly, a two-word line answered
by its first word, `hello world` answered as `hello`,
Caps Lock's capitals and their turning off, a figure
and its shifted mark (`a1!`), and `memory` answered as
it always was. On the USB road, the same grammar from
the keyboard's own reports — the count in the `usb`
word's answer (10) is the road's own evidence, as at
Stone 6 — with Caps Lock making its capitals by its
usage. The whole earlier proof set passes unchanged.

Honest limits: the line still gathers at most 48 keys,
so a line — and with it a note's text — is at most 48
letters long; the keypad and the keys beyond the common
board (function keys, the arrows) are not spoken yet;
and a capital command word is an unknown word — the
machine's words are still spelled small, and it says so
kindly when it meets one it does not know.

### Stone 13 — A pointer

The face of light gains a pointer. `src/mouse.nifla`
wakes the machine's PS/2 mouse — the mouse door of the
keyboard's own controller opened, and the word sent
that starts its reports — and gathers its three-byte
packets into a small desk, polled once a pass of the
main loop. The controller's arrangement byte is never
read or laid, for two honest reasons: its answers come
back as keyboard-side bytes, which the keyboard's
interrupt takes for its own ring before any poll could
read them; and nothing needs it — the mouse's interrupt
could never reach this system anyway, the language's
boot stub masking the second interrupt controller
whole, so polling is the only road the mouse could ever
be heard on. The keyboard's bytes are never read by
this driver: the standing word at the controller's door
tells whose byte waits, and a keyboard byte stops the
asking, for the keyboard's interrupt to take as it
always has.

The arrow is drawn by the pixel face (`pixarrow` in
`src/pixface.nifla`): a hand-drawn shape, black with a
white edge so it reads on any ground, standing in a
sixteen-by-sixteen square whose own pixels are first
kept in a save block and laid back when the arrow moves
on — the desktop under it is never harmed, and each
pass of the loop takes the arrow off before anything is
drawn and lays it again at the pass's end. A fresh
press of the mouse's first button with the arrow's
point on the feather's panel asks for the feather, and the
receiving is the very doing the word `feather` has always
had — the two askings gathered into one at this stone.

Proven by `prove-stone13.sh`: the shipped disc booted
from the ISO file, the bench's mouse driven through the
monitor — the arrow standing at the screen's middle
when the desktop rises, following a move (the monitor's
own reckoning: right and down are forward), the desktop
whole where it left, no green anywhere before the
press, and the feather's green panel standing after a
press on its panel, with `hello` still answered in
light afterward. The whole earlier proof set passes
unchanged.

Honest limits: the pointer lives on the face of light
only — the text face has none, as it never has; the
mouse spoken is the PS/2 mouse, and a USB mouse is a
later road if it is ever taken (the USB road today
carries a keyboard, Stone 6); the arrow's travel is
polled, so it moves in the loop's own steps, not in an
interrupt's; and the one button-press the desktop yet
understands is the feather's panel — the rest of the
desktop does not answer presses yet.

### Stone 14 — Two windows

On the face of light, the welcome panel and the feather's
panel stand as windows now. Each is framed in gray, and
each carries a title bar across its top with its plain
name — Welcome, Feather — and a close mark, a small x at
the bar's right end. One window stands forward: its
title bar is blue, the other's quiet gray, and whenever
the standing changes the windows are painted
back-to-front, so the forward window always stands
whole. The standing itself — which windows are open,
which is forward, and whether a feather has visited — is
kept in the pixel face's desk (offsets 172 to 184),
where the face keeps all its estate; the painting is
`paintwindows` and its helpers in the main body.

The feather's window stands around the panel the feather
has always painted, with its title row above it. Before
any visit, its body says so in plain words: "No feather
has visited yet." A visit — by the word `feather`, or by
the pointer's press on the panel, as since Stone 13 —
opens the window if it stood closed, brings it forward,
and the feather's cells stand in it afterward, kept by
the window until it is closed or the face is drawn
again; the showing itself is the same cell-by-cell
light as Stone 9's.

Bringing forward and closing are a person's own acts:
the Tab key brings the other window forward, and a
press of the pointer on a window brings that window
forward; the Escape key closes the forward window back
to the desktop, and a press on a window's close mark
closes that window, its place painted as the plain
desktop it covered. The word `welcome` opens the
welcome window again and brings it forward, as `feather`
does for its own, and the invitation line on the face
of light names `welcome` among the words now.

Proven by `prove-stone14.sh`: the shipped disc booted
from the ISO file, the windows driven as a person
drives them — Tab bringing each forward in turn (the
title bars read back as pictures: blue forward, gray
behind), a press on the feather's panel visiting with
its window forward, Escape closing the feather window to
a black desktop with the welcome forward in its place,
the word `feather` opening the window and visiting
again, a press on the welcome's close mark closing it
while the feather stands whole, the word `welcome`
opening it again forward, and `hello` answered in
light at the end. The whole earlier proof set passes
unchanged.

Honest limits: the windows live on the face of light
only — the text face keeps its one welcome panel and
has no windows (the word `welcome` there answers in
plain words that the face has no windows to open); the
two windows stand each in its own place and do not move
or change size, and they do not overlap one another —
each paints whole over the desktop, never over its
sister; and where the feather window's ground meets the
answers region, the layering is the desktop's own, as
it has been since Stone 9: an answer printed afterward
may cross the window's lower rows, and the window
paints whole again whenever its standing changes.

### Stone 15 — Notes that stay

The typing line's longer lines (Stone 12) gain their
keeping. The word `note` keeps the rest of its line —
`note` and then the words — as a note on a page of
eight, and the word `notes` shows the page: a heading
that says where the notes live, then each note in its
turn, on either face. A note is kept as bytes in the
main body's page — its length and its letters — and is
shown from its bytes, letter by letter.

When a keeping disk stands ready (Stone 8's disk, given
over at the gate), the page is written through to it
and read back at boot, so the notes stay: the page
lives on the disk beyond the settings card and beyond
the setup clearing's reach — a small header on sector
64 and one sector to a note, sectors 65 onward
(`notesload` and `notesave` in `src/diskkeep.nifla`).
Notes kept during a session before the disk is given
over are written to it at the gate's yes, as the card
is. With no keeping disk, the page lives for the
session only, and every answer says so in plain words:
"Your note is kept until the machine is turned off."
The setup gate stands exactly as Stone 8 left it — the
asking writes nothing, the exact word `yes` alone lets
the keeping begin, and a gate answered otherwise
leaves the disk byte for byte as it was, notes or no
notes.

Proven by `prove-stone15.sh`: one disk through two
lives on the text face (the gate's yes, two notes
answered as kept on the disk and shown; the disk
booted again reading them back at boot, a third note
joining them), the disk image's own bytes checked
afterward (the header on sector 64 and the three notes
in their sectors, word for word as typed); two boots
with no disk (a session note kept and said to be
session-only, and the next boot's page empty again);
the shipped disc on the face of light with the keeping
disk attached, the notes drawn in light; and a second
disk never given over — a session note typed, the gate
answered no, and its bytes afterward exactly as they
were. The whole earlier proof set passes unchanged.

Honest limits: the page holds eight notes, and says so
plainly when it is full; a note is one typed line at
most — the typing line's own measure, 48 keys, less the
word `note` and its space — and there is no erasing or
editing of a kept note yet; the words `note` and
`notes` are not named on the desktop's invitation line,
which has no room left on the face of light's narrower
grid — they answer to their names all the same.

### Stone 16 — Our own EFI doorman

The disc's second door is Cardnull's own now too.
Where GRUB stood at the EFI door since Stone 9, there
stands a loader of this repository's own writing:
`boot/cardnull-efi.c`, a freestanding C program, and
its handover, `boot/cardnull-efi-hand.S`. It does at
its door what the BIOS doorman does at his, and
nothing more: it reads the system and its three
modules from the EFI system partition it stands on
(the partition's own copies under \boot), asks the
firmware's graphics for the very picture the system's
own header asks for and keeps the grant, lays the
system's ELF segments where they belong, and lays the
multiboot information down in the BIOS doorman's own
shape — the information at 0x4000, the module table at
0x4400, the memory map at 0x4800, the modules in a row
at 0x300000. The map is the firmware's own, turned
into the multiboot reckoning: the free memory, and the
loader and boot-services kinds that become free when
the services are left, count as available; the ACPI
tables' ground keeps its own kind; the rest is marked
not to be used. Then it leaves the boot services —
taking the map again at the door when its key has gone
stale, as the firmware's own road prescribes — and
walks the machine down out of the firmware's 64-bit
world into 32-bit protected mode with paging off,
handing over with the multiboot mark in EAX and the
information's address in EBX, interrupts off: the very
handover the BIOS door makes. If anything it needs is
not found — a file, the system's shape, the picture it
asks for, the low pages the handover stands on — it
says so on the firmware's own screen in plain words
and stops, rather than hand over a machine half-laid.

The building of it, told honestly: the bench's clang
compiles the loader for the Windows x64 calling way
the UEFI world speaks (`--target=x86_64-pc-windows-gnu`,
freestanding), the system linker lays it as a PE file
of the i386pep kind, and a two-byte patch in
`build-iso.sh` sets the PE subsystem field to the EFI
application kind, which the linker will not name. The
road was spiked before it was trusted: a first small
application that only spoke a line and filled the
graphics screen red was built the very same way and
booted under the bench's firmware, and filled the
screen red, before the loader itself was written. The
protocol shapes in the loader's source are the UEFI
specification's own, written out by hand; no library
stands between the loader and the firmware.

And GRUB is gone from the disc whole: the EFI
partition holds Cardnull's own BOOTX64.EFI and the
system and its modules, and the `/boot/grub/grub.cfg`
directions file the old door read no longer stands on
the disc at all.

Proven by `prove-stone16.sh`: an audit of the built
disc — its file list read back and its EFI partition's
list read, nothing named for GRUB anywhere on either,
and the BOOTX64.EFI known as Cardnull's own by its
plain-words failure line standing inside it — then the
shipped disc booted under OVMF through the new door
with Stone 9's own scenario (the desktop drawn in
light, the clock's hand moving, the feather's visit in
its green), and the same disc booted through the BIOS
door with the same scenario, unregressed. The whole
earlier proof set passes unchanged — Stone 9's fourth
boot, which always went through GRUB's EFI door
before, goes through Cardnull's own now.

Honest limits: the loader walks the UEFI world's
common road — a 64-bit firmware whose graphics offer
the asked-for shape, and its applications laid in the
low memory the handover's 32-bit reach can touch, as
the bench's firmware (OVMF) lays them; a firmware
offering no picture of the asked shape is told so in
plain words and the loader stops, rather than hand
over a dark machine; the memory map handed over is
the firmware's as it stood at the leaving; and the
loader is as small as its work — it knows the one
disc shape it was written for, the system and its
three modules under \boot, and no other.

### Stone 17 — The stick

Cardnull now also travels on a stick. `./build-stick.sh`
lays `dist/cardnull-stick.img`: the disc's own bytes —
the very ISO of the witness below — with the ISO's
unused system area (its first sixteen sectors) given
to booting as a hard disc. Sector 0 is a master boot
record of Cardnull's own (`boot/cardnull-mbr.asm`): a
small stub that copies itself out of the way, reads
the BIOS bootloader from the sectors after it to the
doorstep at 0x7C00, and jumps to it, the firmware's
drive number carried through untouched. The partition
table names one bootable partition spanning the whole
image, as a courtesy to tools that ask; nothing in the
boot path consults it. Past the system area the image
is the disc, byte for byte — the system, the modules,
and the EFI system partition all ride along as files
in the ISO, exactly as on the disc. No GRUB, no Linux,
no emulator stands on the stick: the firmware boots
the record, the record loads Cardnull's loader, and
the loader brings up Cardnull natively, as a USB hard
disc.

One honest correction belongs to this stone, in the
open as corrections are kept here: the first sketch of
the stick supposed the bootloader would run unchanged
once staged — and it does not, for a reason of
measure. The loader's reckoning is the CD's: a sector
is 2048 bytes, and the volume descriptor stands at
sector 16. A hard disc's sectors — and a stick's,
booted as one — are 512 bytes, so the descriptor
stands at device sector 64 there, and every read must
be four device sectors with its address multiplied by
four. So the bootloader learned to ask the device its
measure once at the door (the BIOS's own question,
int 13h AH=48): on a 512-byte answer its packet
translates every read; on any other answer, or if the
question fails, the CD measure stands — and the whole
regression below proves the CD road byte-for-byte the
road it always was. The ISO filesystem is then walked
exactly as on the CD; only the reckoning of its
sectors changes. (The same visit also corrected a
stale line in the bootloader's own header, which still
said the EFI door opened through GRUB; Stone 16 had
already replaced it.)

Proven by `prove-stone17.sh`, all PASS: the image's
shape (the disc's own length; the boot signature; the
one bootable partition spanning the whole image; the
bootloader byte for byte in the sectors after the
record; the volume descriptor untouched at byte
32768; the image past the system area identical to
the disc) — and a boot: QEMU presents the image as a
USB storage device, SeaBIOS boots it as a hard disc,
and the drawn desktop rises with the clock's hand
moving and the feather's visit in its green (Stone 9's
drawn-desktop scenario). The full earlier proof set
passes unchanged after the bootloader's new question.

**Writing a stick, for the day there is one.** Writing
the image erases the stick whole — everything on it
goes. On a Mac or a Linux machine: build the image
(`./build-stick.sh`), find the stick's device name
(on a Mac, `diskutil list`; on Linux, `lsblk`), unmount
it (Mac: `diskutil unmountDisk /dev/diskN`), and write
the image over the whole device, not a partition of
it: `sudo dd if=dist/cardnull-stick.img of=/dev/diskN
bs=1m` — then eject it (Mac: `diskutil eject
/dev/diskN`). On Windows, a writing tool (Rufus or
balenaEtcher) set to write the image raw — Rufus calls
it DD mode — does the same. Then put the stick in the
machine to boot, open its boot menu, and choose the
stick (it will be named as a USB hard disc); Cardnull
rises as it does from the disc's BIOS door.

Honest limits: the stick boots by the BIOS road — a
machine that offers only UEFI, with no legacy door,
will not boot it this way (the disc's EFI door is the
road for such a machine); the proof above is the
bench's USB emulation, and **the physical witness is
not covered**: no real stick in a real machine has
booted this image yet, and this section does not
pretend otherwise. The keeping disk is a separate
device as always — a stick made from this image is
the system, not the keeping disk, and notes and the
settings card live on the keeping disk as before.

### Stone 18 — A voice

The machine has a small voice now, and it is the last
stone of this ladder. `src/speaker.nifla` speaks to
the PC speaker from the floor: the programmable
timer's second channel is the throat (set counting in
its square-wave way with a divisor of 1,193,182
divided by the pitch, it hums at that pitch), the
speaker gate at port 0x61 lets the hum out and stills
it, and the waits are read off the timer's first
channel, whose count the BIOS leaves falling at the
timer's own rate — latch it, read it, reckon how far
it fell. Every wait is bounded twice over (the count's
wrap is reckoned in, and a guard ends the wait if the
count does not move), so the sound can never hold the
machine: a timer that stands still, or a speaker path
that is absent or strange, costs a little silence and
nothing else.

Three sounds are made, all decided in the main body:

- **The welcome.** Three gentle notes rising — the
  C, E, and G of the middle octave (523, 659, 784),
  the last held a little longer, about two thirds of
  a second in all — sounded as the drawn desktop
  rises, on either face.
- **The refusal.** One low note (the G below middle
  C, 196), about a fifth of a second, when a command
  is refused: a word the machine does not know, and
  the feather's two refusals (no feather on the disc;
  a feather not whole). The old word 'guest' is not a
  refusal — it is answered with the way to the new
  one, and no note sounds for it.
- **`chime`.** A new word (kind 11): the welcome
  sounded again, and a line to say so — "The welcome
  chime, once more."

Proven by `prove-stone18.sh`, all PASS. Its first boot
wires the speaker to the bench's wav capture and opens
a capture window around each event (the bench's
capture delivers the speaker's active samples, so the
proof asserts on those windows exactly): the welcome
in its window (a tone whose crossing-rate sits in the
chime's band), the refusal in its (one low tone), four
seconds of idle holding **no loud sample at all** —
the silence discipline — and the word 'chime' bringing
the welcome again in its window. Its second boot has
**no audio device attached at all**: the text face
rises, 'chime' is answered in plain words, and typing
is unheld — the evidence that machines without the
speaker path are unaffected. The full earlier proof
set passes unchanged. (One bench note, kept honestly:
in this stone's full regression run, prove-stone17.sh
once failed on a truncated screendump read inside the
harness — the same scenario had passed inside
prove-stone9.sh minutes before, and prove-stone17.sh
passed clean on its re-run; the fault was the bench's
reading of a half-written picture, not the system's.)

Honest limits: the voice is the PC speaker **where
one is present** — many modern machines have none, or
route it nowhere a person can hear, and on such a
machine the notes are counted out to silence and
everything else is exactly as it was; QEMU's emulation
of the speaker is this stone's bench proof, as with
the other stones' devices. The pitches are the
timer's arithmetic, within a fraction of a percent of
their names. And the voice says only these three
things; it has no words, and the desktop's law of
plain words is unchanged — the sounds accompany the
words, they never replace them.

### Stone 19 — The files window

A third window stands on the face of light now, opened
by the new word `files` (kind 12). It lists what the
fitted disk actually holds — and what the disk honestly
holds today is the notes page of the CNN3 store
(sectors 64 onward, Stone 15): the window is a list of
exactly those notes, each entry the note's own words,
and no filesystem is invented beyond them. The picked
entry stands white on blue; picking one — a press of
the pointer on its row, or the up and down arrow keys
while the window stands forward — shows that note's
whole words at the window's foot, under the plain label
"The note you picked:". Tab cycles through all three
windows now, Escape closes the forward one as before,
and each window's close mark still closes it, the files
window's included. The window's standing lives in the
pixel face's desk beside the others' (offsets 188 to
204), with the main body's facts — how many notes stand
kept, whether a disk is keeping them, whether one is
fitted at all — copied into the desk whenever they
change, so its painting can say plainly where the notes
live.

With no disk fitted, the window says so in plain words
— "There is no disk fitted." and "Nothing is saved." —
and shows no entry at all; a disk fitted but not yet
given over is told the same honest way ("This disk is
not keeping your choices yet." / "Nothing is saved on
it."), and a keeping disk with an empty page says that
instead. Notes kept only for the session are never
shown as if they were saved.

Proven by `prove-stone19.sh`: a keeping disk prepared
with three known notes in the CNN3 store (the settings
card on sector 8, the header on sector 64, one sector
to a note — the shape Stone 15's proof checks byte for
byte) is booted with the shipped disc, the word `files`
is typed, and the window's rendered list is **decoded
letter by letter** against the system's own letter
shapes and compared against the known notes; the down
arrow and then a pointer press each move the pick, and
the picked note's whole words must stand at the
window's foot; Tab cycles through all three windows;
Escape closes the files window back to the desktop. A
second boot with no disk at all reads the plain
no-disk words back the same way, and checks that no
picked note is shown.

Honest limits: the list is the notes page and nothing
more — the store holds no other kind of file, so the
window shows no other kind; a note's entry is its whole
text (a note is one line of at most 43 letters, and the
window is wide enough for it whole). The files window
stands on the face of light only; the text face answers
`files` as it answers `welcome`, in plain words. The
word `files` is not named on the desktop's invitation
line, as `note` and `notes` are not. And the window is
a reader, not an editor: a note is still kept by the
word `note`, and there is still no erasing or editing
of a kept note.

### Stone 20 — The settings window

A fourth window stands on the face of light now, opened
by the new word `settings` (kind 13). Two choices are
set there **by clicking**: the time zone — "Eastern
time" or "World's standard time", under the plain label
"Time zone:" — and whether the welcome chime sounds —
"Chime on" or "Chime off", under "Welcome chime:". Each
choice stands as its own row, and the one that truly
stands is shown white on blue with the pick mark, the
files window's way; a press of the pointer on a choice's
row sets that choice. The window shows the choices as
they actually stand — its time zone from the very
offset the bar's clock reckons by, its chime from
whether the chime is on — and the typed words follow it
and it follows them: `eastern` and `utc` move the
window's pick as they move the clock, and `chime` is
governed by the standing, answering in plain words
("The chime is off, so nothing sounded.") when the
chime stands off. The refusal's low note is not the
chime and sounds as it always has. Tab cycles through
all four windows now, Escape closes the forward one,
and the window's close mark closes it like the others'.
Its standing lives in the pixel face's desk beside the
others' (offsets 208 to 216), the main body's facts
copied in whenever they change.

The choices are kept the way the time choice has been
kept since Stone 8: on the fitted keeping disk's
settings card (sector 8), which grows by one byte at
its end — the chime byte, fourth on the card: 1 when
the chime stands on, 2 when it stands off, and 0 when
no choice was ever kept there, so a card laid before
this stone keeps the chime on, as it always sounded.
A click on a keeping disk writes both choices through
at once, and the window's foot says so: "Your choices
are kept on the disk." With no keeping disk the window
says plainly, "Your choices last only for this sitting."
— with "There is no disk fitted." or "This disk is not
keeping them yet." beneath, as the case stands — and
the choices still work for the sitting, exactly as
honestly as the typed words have always put it.

Proven by `prove-stone20.sh`: a keeping disk prepared
with an Eastern card (its chime byte 0, as an older
card carries) is booted with the shipped disc at a
bench clock where Eastern reads 19 and the world's
standard 00; the word `settings` opens the window and
its rendered choices are **decoded letter by letter**
against the system's own letter shapes; the typed word
`eastern` is answered as before; a pointer press on
the world's-standard row moves the bar clock's own
rendered figures to 00, and a press on the chime-off
row stands the chime off in the window; Tab cycles
through all four windows and Escape closes the
settings window. The disk's bytes are then checked —
the card carries offset 64 and chime byte 2 — and a
second boot on the same disk, choosing nothing, finds
the clock already at 00 and both choices as they were
left: they persisted from the card. A third boot with
no disk at all reads the plain sitting-only words back
and clicks the clock over for the sitting.

Honest limits: the settings window stands on the face
of light only; the text face answers `settings` as it
answers `welcome`, in plain words. The word `settings`
is not named on the desktop's invitation line, as
`files` is not. The chime's standing governs the
welcome chime — at the desktop's rising and at the
word `chime` — and nothing else that sounds; and a
choice made with no keeping disk is gone when the
machine is turned off, as the window itself says.

### Stone 21 — The editor window

A fifth window stands on the face of light now, opened
by the new word `editor` (kind 14). Here a note is
**written and changed in a window**, not only by the
word `note` — and it is kept to the very same CNN3 note
store that word keeps to: the same page in the main
body's keeping, written through by the same `notesave`,
so a note kept here stands in the files window and in
the reckoning of the word `notes`, and theirs stand
here. Nothing about the store changed; the window is a
second road to it.

The window stands in two ways. In its **picking way** it
lists "Write a new note" first, then every kept note,
the picked one white on blue with the pick mark, the
files window's way; the up and down arrow keys or a
press of the pointer on an entry's row pick, and Enter
— on an empty typing line — takes the pick into the
**writing way**. (A line with words on it is a command,
as it always is; the window never takes a typed word's
Enter from it.) In the writing way the note's words
stand as a draft: a note being changed is copied in
whole, a new note starts empty, and the desktop's own
typing writes into the draft — the shift keys and Caps
Lock resolve exactly as they do on the typing line,
Backspace forgets the draft's last letter, and Enter
keeps the draft back to the same slot, so a changed
note keeps its place on the page. A press of the
pointer on the keep row keeps the draft the same way.
The draft lives in a ninth slot of the notes block,
beyond the eight the disk carries; it reaches the disk
only by being kept, through the store's own path.

A note holds **forty-three letters at most** — the
typing line's own measure, the measure the word `note`
has always kept by (its line holds forty-eight keys,
and the word and its space take five) — and the
writing way says so in plain words, "A note can hold
43 letters at most.", rather than letting the words
run past it in silence: typing past the measure simply
adds nothing, and the draft that stands in the window
is the whole of what will be kept. Tab cycles through
all five windows now, Escape closes the forward one
(a draft not yet kept is thrown away with the window),
and the window's close mark closes it like the others'.
Its standing lives in the pixel face's desk beside the
others' (offsets 220 to 232); the count and the keeping
it speaks of are the files window's copies in the same
desk, the same facts.

The honesty is the store's own, said in the window:
with a keeping disk, "Your note will be kept on the
disk."; with none, "Your note will be kept only for
this sitting." — with "There is no disk fitted." or
"This disk is not keeping notes yet." beneath, as the
case stands — and the note still lives for the sitting,
in the window's list and in the word `notes`, exactly
as the answers have always put it.

Proven by `prove-stone21.sh`: a keeping disk prepared
with one known note is booted with the shipped disc;
the word `editor` opens the window and its rendered
list is **decoded letter by letter** against the
system's own letter shapes; a pointer press picks the
kept note and Enter shows its whole words as the
draft; a new note is typed and kept, and stands in the
list; forty-six letters typed at a fresh note stop at
forty-three, and that draft is thrown away by Escape —
the page still holds exactly two notes. The kept note
is then changed in the window (its last word rubbed
out, another typed) and kept back to the same place;
the files window lists the changed words from the same
store; Tab brings the editor forward among the five
and Escape closes it. The disk's bytes are then
checked: the CNN3 header counts two notes and the
second sector carries the changed words — the window
truly wrote through the store. A second boot with no
disk at all reads the plain sitting-only words back
from both of the window's ways, keeps a note for the
sitting in the window, and finds it again in the
reckoning of the word `notes`.

Honest limits: the editor window stands on the face of
light only; the text face answers `editor` as it
answers `welcome`, in plain words. The word `editor`
is not named on the desktop's invitation line, as
`files` and `settings` are not. A note is one line of
words, as the store has always held it — the window
writes the line the store holds, no longer and no
otherwise shaped. Editing speaks to the notes page
only; the settings card is the settings window's, as
it has been since Stone 20.

### Stone 22 — Window dragging

The windows move now: **a window is dragged by its
title bar with the pointer.** A press of the pointer's
first button on a window's title bar — anywhere on the
bar except its close mark, which still closes, as it
always has — takes hold of the window and brings it
forward, as any press on a window has always brought
it forward. While the button stands held, the window
follows the pointer by the same hold (the place within
the bar where it was taken is kept, so the window does
not jump to the pointer); letting the button go sets
it down. The drag is reckoned in letter cells, the
measure every window's place is reckoned in, and a
window is kept **whole on the desktop**, simply
clamped at the edges: its left stands between the
desktop's left edge and the place where its right edge
meets the desktop's right edge, and its top between
the top bar's underside and the place where its bottom
meets the desktop's foot. As a window moves, the
ground it stood on is filled back to the plain desktop
and the windows are painted again, so a window that
stood under the dragged one stands whole in its place
— the same manners closing a window has always kept.

The geometry discipline is the one the windows have
kept since Stone 14, now made literal: **a window's
place is one reckoned place, read by the painter and
the pointer alike.** Each window's left and top live
in the pixel face's desk — the welcome's at 140 and
144, where they have always lived, and the feather's,
files, settings, and editor windows' at 236 to 264,
laid at the face's rising from the places their
measures first reckon (centered, at the layout's rows
14 and 17) — and a window's own left/top reckonings
(the feather's `fwleft` and its kin) read that place,
while its width and height are reckoned as before. The
main loop's pressing — the drag's taking hold and
following, the close marks, and every content press:
the files window's rows, the settings window's
choices, the editor window's rows, the feather's panel
— reads a window's place only through one set of
measures (`winleft` and its kin) standing on those
same reckonings, so after a drag a click lands on the
row that stands under it, because painter and pointer
were never reading two places. When windows overlap, a
press on a title bar takes the forward window first —
its bar is the one standing visible. The pointer's
save and laying back are untouched: the arrow is off
the screen while a pass draws, as it always is, and is
laid again at the pass's end over its kept patch, the
whole sixteen-by-seventeen footprint (the pointer
trail fix), so a drag — the pointer moving more than
ever — leaves no trail of it. Tab, Escape, the close
marks, and the typed words (`welcome`, `files`,
`settings`, `editor`, `feather`) all work as before,
from wherever a window now stands.

One building note, recorded honestly: the desk's
numbers are read back unsigned, so a dragged *offset*
from a window's first place — which goes negative the
moment a window moves up or to the left — came back as
a number near four billion on the first bench build,
and the painter wrote to wild addresses and the
machine reset. That is why the places themselves, and
never offsets, are what the desk holds: a place is
never negative, by the clamping above.

Proven by `prove-stone22.sh`: a keeping disk prepared
with two known notes is booted with the shipped disc;
the word `files` opens the files window at its first
place and its rendered list is **decoded letter by
letter** against the system's own letter shapes; the
pointer is laid on its title bar, the button pressed,
and the pointer carried — button held, in small steps
— five cells across and ten rows up. On release the
window renders at the new place: its title, heading,
and list are decoded there, letter by letter. Every
pixel of the ground it stood on that neither its new
place nor the feather window behind it covers is
checked plain black — no remnants, compared the way
`prove-pointertrail.sh` compares the whole desktop. A
press on the second note's row **in the dragged
window** picks that note, its whole words standing at
the window's foot, and a press on the close mark at
the dragged place closes the window.

Honest limits: a dragged window's new place **lasts
only for the sitting** — nothing writes it to the disk
or the disc, and the next boot lays every window where
its measures first reckon it, as before. Dragging is
the pointer's alone: no key moves a window, and the
text face has no windows to move, as it never has. A
window dragged over the desktop's own words (the
invitation, the answers) covers them, and moving it
away leaves the plain desktop there, not the words —
the same manners opening and closing a window have
always kept; `clear` draws the face whole again.

### Stone 23 — The bar's menu

The top bar answers the pointer now: **a press on the
Cardnull bar opens a small menu of plain words** just
under the bar, at the desktop's left — the five
windows' names, one to a row: **Welcome, Feather,
Files, Settings, Editor**, the names the desktop
already gives them. A press on a choice opens that
window (or brings it forward), **exactly as the
choice's typed word does** — the Feather choice asks
for the feather through the door, as the word
`feather` does, and the Editor choice opens the editor
in its picking way, as the word `editor` does. A press
anywhere else puts the menu away without opening
anything, and so does the Escape key — while the menu
stands open, Escape is the menu's, and closes no
window. A press that meets the menu is never a
title-bar drag (Stone 22): while the menu stands open,
every press is the menu's alone, and the bar itself
answers no other press — no window's title bar can
stand in its row, since a drag keeps every window's
top at row 1 or below — so the bar's press is the
menu's alone too.

The menu is desktop chrome, kept under the windows'
own discipline: plain words in the pixel face, no
codes, and **its place reckoned once** — its left,
top, width, and height in letter cells (`menuleft` and
its kin in the main body: left cell 0, top row 1,
twelve wide — room for the longest name, Settings —
and five high, one row to a choice) — read by its
painter and by the pointer's pressing alike, so the
two can never disagree about where the menu stands.
Its standing lives in the pixel face's desk at 268,
with the windows' standings; while it stands open it
is painted last, over everything, and putting it away
wipes its ground back to the plain desktop and paints
the windows again, so whatever stood under it stands
whole once more. A clearing of the face (`clear`) puts
it away too. The typed words keep working exactly as
before, and the bar's clock keeps telling time above
it all.

Proven by `prove-stone23.sh`: the shipped disc is
booted with no disk fitted; a press on the bar opens
the menu and its five rendered choices are **decoded
letter by letter** against the system's own letter
shapes. A press on the Files choice opens the files
window — its title and its plain heading ("There is
no disk fitted.") decoded at the window's own place —
and Escape closes it again, as it always has. The
menu is reopened and dismissed by a press on the plain
desktop elsewhere: every pixel of its ground stands
plain desktop again, no window has opened, and the
welcome window's title still decodes — the desktop
whole. The typed word `files` opens the files window
again, exactly as before. Finally the menu is opened
once more and Escape puts the menu away and no window
with it — the files window's title still decodes — and
the bar's clock still stands at its right end.

Honest limits: the menu is the pixel face's alone, as
the windows are — the text face has no pointer and no
bar to press, as it never has. The menu holds no
standing of its own beyond open or closed: it is not
kept anywhere, and each boot starts with it closed.
(Stone 25 grows the menu by a sixth choice, Rest,
beneath these five — the menu six rows high, its
reckoned place unchanged in kind; see Stone 25's
section. This stone's proof still checks the five it
always checked.)

### Stone 24 — A paint feather

A second feather rides the disc now, and it draws:
**the paint feather** (`src/paint-feather.nifla`,
built with `niflac --bare --guest --feather` like the
welcome feather, riding as its own module `paint.fea`
with its own card at its own head). The word **`paint`**
opens a sixth window — the paint window — and asks for
the feather through **the same feather door** as the
welcome feather: both doormen (BIOS and EFI) now carry
three modules, the boot lift tells the two feathers
apart by the name on the card (`paintmark` in
`featherdoor.nifla` — the name only routes the module),
and **each feather is let in by its own card's
reckoning, on every visit, exactly as the one feather
always was**. Neither's check is weakened by sharing
the door. On its opening visit the feather paints its
whole window into a second block of cells the host
holds and shows 1:1 (the feather-paint fix's
discipline, carried): an invitation in words, a row of
**six color swatches — Red, Green, Blue, Purple,
Orange, Black** — the chosen color **named in words**
("Color: Red" at the opening, the chosen swatch
carrying a star), a **Clear** word on a red ground,
and an empty canvas on a light-gray ground.

**The contract, as it stands, and the shape it
honestly gives.** A feather is handed one number
across the desk (`guestvalue`), the screen it is to
paint (named in the doorstep's top word — here the
paint window's cell block), and the way back
(`guestgive`). It does **not** own the machine: the
compiler refuses a guest the timer, the keyboard, and
the disk, and there is no pointer tool on either side
of the door — so a feather cannot hear the mouse
itself, and this one does not pretend to. What the
contract does carry is the desk, used as a
conversation of visits: while the paint window stands
open, **a press of the pointer inside its shown cells
is carried across the desk as another visit** — gift
1000 plus the press's row times 100 plus its column,
in the very cells the feather paints — and **the
feather itself reckons what the press means**: a
press on the swatch row chooses that color, a press
on the Clear word empties the canvas, a press on the
canvas paints that cell in the chosen color, and a
held drag paints as it goes, press by carried press.
The host is a courier of presses and a keeper of
cells; **every mark in the canvas is the feather's
own**, laid in answer to a press it was handed. The
chosen color is the feather's keeping too, and since
a feather's heap is fresh each visit, it lives where
it can stand between visits: in the cells themselves,
as a figure in a cell the window never shows. The
paint window itself is a window like the others — it
drags by its title bar, Tab reaches it, Escape and
its close mark close it — and the bar's menu keeps
its five choices: `paint` is a typed word, as the
feather's own word has always been a word.

Proven by `prove-stone24.sh`: the shipped disc is
booted at the BIOS door, the word `paint` is typed,
and the door's plain-words line ("The paint feather
visited. Pick a color, then draw.") is **decoded
letter by letter**, as are the feather's invitation
and its named color in the window; the six swatches
are read back in their colors and the canvas empty.
Then the bench's PS/2 mouse — the real pointer road —
**presses a canvas cell** (it stands Red), **drags**
across the canvas (the crossed cells stand Red),
**presses the Blue swatch** ("Color: Blue" decodes,
the star stands on Blue and has left Red), **presses
the canvas again** (Blue), and **presses Clear** —
every painted cell back to the canvas ground, the
swatches and the chosen color still standing.

Honest limits: the drawing lives for the sitting —
the canvas stands in the host's kept cells, nothing
writes it to a disk, and a reboot starts with an
empty canvas and Red chosen. The canvas is the
window's shown region (seven rows by forty-eight
cells of the cells' reckoning), and its colors are
the six a cell's ground can honestly be among the
first eight of the sixteen — bright grounds would
fall under the color byte's blink reckoning, so they
are not offered. A press is carried once a pass of
the main loop at most, so a very fast drag can step
over a cell the way a fast hand steps over a square
of paper. The paint window is the pixel face's, as
every window is: on the text face the word `paint`
is answered plainly, as `files` and `editor` are. And
the door's standing honesty is unchanged: host and
feather share one privilege level and one memory, the
card proves the bytes match it and nothing more, and
a faulting feather stops the whole machine.

### Stone 25 — A kind shutdown, with restart

The machine can rest now, kindly. The word **`rest`**
offers the resting, and so does the bar's menu, which
gains a sixth choice, **Rest**, under Stone 23's five
window choices (the menu is six rows high now, its
place still reckoned once and read by painter and
pointer alike; Stone 23's proof still checks its five,
and this stone's proof checks all six). Choosing Rest
offers **two plain-words choices**: on the face of
light a small panel stands at the desktop's middle —
its place reckoned once, like the menu's — headed
**Rest**, with **Shut down** and **Restart** one to a
row, and a third row, **Stay**, which simply puts the
panel away; a press anywhere else, or Escape, puts it
away too. On the text face, which has no pointer, the
word offers the choices in words and the next typed
line names one. The words **`shutdown`** and
**`restart`** name the two choices directly as well.
The panel's standing lives in the pixel face's desk
at 292, beside the menu's. The doors themselves —
the ACPI power word, the reset words, the final
halt — live in a new library, `src/rest.nifla`; the
kernel is still several files, never one big one.

**The flush, said truthfully.** Either choice first
flushes the disk — and what "flush" honestly means
here is narrow, because this system keeps no cache of
its own: every keeping (a note, a settings choice, a
time-choice word) is a completed disk writing at the
moment it is made, through `diskwrite`, and nothing
is held back anywhere in the system. So the resting's
flush is a **final writing-through**: when a disk is
keeping things, the kept settings card and the whole
notes page are written once more, whole, through the
same `rememberall` and `notesave` every keeping has
always used — and then the drive is sent **its own
flush word** (the ATA flush-cache command, 0xE7, in
`diskkeep.nifla`'s `ataflush`, its waits bounded), so
anything the drive itself still holds in its own
cache is committed too. That is all the flushing
there honestly is, and it is done before either
resting, whichever was chosen.

**Shut down** then says its goodbye in plain words —
"Goodbye for now. Thank you for using this
computer.", and, when a disk is keeping things, "Your
notes and choices are kept on the disk." — and tries
the ACPI power doors (`powerofftry` in
`src/rest.nifla`): a sixteen-bit word to the ACPI
power-management control door, the sleep-enable bit
standing with that door's sleep kind for turning off
whole. The doors are tried in turn — a door a machine
does not have takes the word into unclaimed air and
nothing happens. **The bench's own door was measured,
not guessed**: read back through the bench monitor
from the machine's own ACPI tables, its FACP names
the control door as **0x0604** and its DSDT's \_S5
package gives sleep kind 0, so the bench's word is
0x2000 to 0x0604, and that door stands first. The
wider doors other machines carry stand after it
(0x6004 with both sleep kinds, the older 0xB004, and
0x4004). Recorded honestly, as this house keeps its
corrections: **the first building of this stone tried
the wider doors first and the bench stayed on** — the
machine said its goodbye, printed the fallback below,
and halted, and the stone's proof passed on the
fallback ending until the tables were read and the
bench's true door (its power base is 0x0600, not
0x6000) stood first. If every door leaves a machine
on, the fallback stands: plain words say "The machine
is still on. It is now safe to turn it off.", and the
machine **halts where it stands** — interrupts off,
the processor sleeping in its halt loop, the goodbye
standing on the screen. On the shipped build the
bench does not reach it: the machine powers off.

**Restart** flushes the same way, says "The machine
will start again now." (and the kept-on-the-disk line,
when it is true), and resets the machine through the
reset doors (`machinerestart` in `src/rest.nifla`):
first the **keyboard controller's reset word** (0xFE
at its door 0x64, through the mouse library's own
bounded wait and writing — the same controller the
pointer speaks to), then the **reset control door at
0xCF9** (the PCI reset door beside the configuration
door at 0xCF8): its hard-reset word, then its
system-reset word. No triple fault is provoked, on
purpose. The machine boots again fresh, and what was
kept before the rest is read back from the disk as it
rises, as at every boot — a note kept before a restart
is there after it, and the settings choices with it.
If neither reset door answered, the machine would say
so in plain words and carry on; on the bench the
controller's word answers at once.

Proven by `prove-stone25.sh`, both halves exercised
for real on the real roads. **Shutdown:** a keeping
disk is fitted; a note is kept by the word `note` and
seen in the files window; the bar's menu is opened
and its **six** choices **decoded letter by letter**;
a press on Rest opens the panel and its four rows are
decoded; a press on Shut down rests the machine —
and the bench's ending is the true one: **the machine
actually powers off under QEMU** (it was gone before
the harness could even send the press's release; the
monitor's door closed under its hand, and the
scenario records the ending in a file the script
reads back, since after any ending the harness's own
quit makes the process gone either way). The disk's
bytes are then read: the CNN3 header counts the note
and its sector carries its words, and the settings
card stands — nothing kept was lost. **Restart:** a
note is kept, the word `rest` opens the panel, a
press on Restart resets the machine, and the scenario
watches the desktop **fall** and **rise a second time
in the same QEMU run** — the drawn desktop standing
again, the welcome window's title decoded again — and
then opens the files window and reads the note kept
before the restart standing in its list, read back
from the disk by the second rising. The whole earlier
proof set passes unchanged — Stone 23's included, its
five window choices standing where they always stood,
with Rest beneath them now.

Honest limits: the power doors are the known doors
named above, tried in turn — a machine whose firmware
names some other door in its tables would stay on and
reach the fallback, which is exactly what the
fallback is for; the tables themselves are not parsed
by the system (the bench's were read by the bench's
own monitor, by hand, and the door the tables named
stands first in the trying). The rest panel and the
menu's Rest choice are the face of light's, as every
window and the menu are; the text face's resting is
the typed gate, whole and plain. A draft being
written in the editor window when Rest is chosen is
a sitting's draft, as it always was — what was *kept*
is what the flush writes through, and the panel's
choosing is a person's own act, like closing a window
on a draft. And the drawing in the paint window lives
for the sitting, as Stone 24 said: a restart starts
with an empty canvas, as a reboot always has.
(Stone 26, below, keeps the picture on a keeping disk
now; that line stands as the record of how it was,
and Stone 26's own limits say where it still holds.)

### Stone 26 — Paint keeps its pictures

The paint feather's drawing stays now, when a disk is
keeping things: **a picture drawn in the paint window
is kept on the fitted keeping disk and stands again
after a restart**, with its colors as drawn, and the
files window can open it again.

**The shape of the keeping, said plainly: it is the
host's, and the feather is unchanged.** A feather is
refused the disk by the compiler — that refusal stands
exactly as it always has — and it needs no disk: the
host already holds the painted cells between visits
(that holding IS the canvas, Stone 24), so the host
keeps the picture. After every press visit that stands
— each one still received through the door's full
reckoning first, the card parsed and the FNV-1a-64
check run, nothing weakened — when a disk is keeping
things, the host writes the feather's painted region
through to the disk at once, and the files window's
standing follows. The picture lives in the disk's
store beyond the notes page, in the store's own style
(`picload` and `picsave` in `src/diskkeep.nifla`): a
header on **sector 80** — the letters C, N, P, one byte
saying whether a picture stands kept, and the feather's
chosen-color figure — and the region itself on
**sectors 81 to 83**: the cells the feather paints
(the text reckoning's rows 10 to 20, columns 14 to 65),
a letter byte and a color byte to a cell, exactly as
the feather left them. Nothing already kept moves:
the settings card still stands on sector 8, the notes
page on sectors 64 onward, and the setup clearing
(sectors 0 to 63) reaches neither, as it has never
reached the notes. At boot a keeping disk's picture is
read back into the main body's keeping, and when the
paint window is next opened — the word `paint`, or
the files window's opening below — the feather's
opening visit paints its fresh window as it always
has, and the host then lays the kept region back into
the cells over it: the invitation, the swatches with
their star, the named color, and the canvas, every
cell as it was left, and the chosen-color figure back
at the cells' own keeping cell, so the feather's next
press reckons from the color the picture was left in.
A picture stands kept while any canvas cell stands
painted; clearing the canvas clear through lets the
keeping go, and the header says so. Marks drawn before
a disk is given over at the gate are kept with the
rest at the first press after the gate's yes, because
what is written is the whole region as it then stands.
With no keeping disk, painting is exactly as Stone 24
left it — for the sitting only — and Paint says
nothing of keeping at all, as it never has.

**The files window opens it again.** The window lists
the kept picture beside the notes, in plain words, on
a row of its own at the window's foot — **"A picture
you painted"** — and the window grew by that one row
(it is fifteen high now; nothing above the new row
moved). The pick runs over the notes and then the
picture: the arrow keys can pick it, and the window's
foot then names it ("The picture you picked:") and
says how it opens ("Press Enter or click it to open
it in Paint."). A press on its row, or Enter while it
stands picked, opens the paint window with the
picture standing in it, through the same opening the
word `paint` makes. The window's standing for the
picture lives in the pixel face's desk at 296, beside
the others'.

**One building finding, in the open, as this house
keeps them.** This stone's first bench build never
rose: the screen stayed at the firmware's text shape,
and the founding proofs failed with it. The fault was
not in the stone's logic — the same kernel booted and
answered through the bench's own loader — but in
measure, the very fault the feather-card adoption
recorded at the BIOS door (see its section below): the
BIOS doorman stages the system file at 0x40000 under a
192 KiB claim, with the modules staged above it, and
this stone's growth carried the staged file's span
past that line (its text reaching 0x719AD in the
stage, where the baseline reached 0x6FF35 — two
hundred and three bytes under the line). The staged
settings then splashed the staged system's tail, as
in the adoption's telling, and the machine never
rose. The remedy is the adoption's own: the doorman's
header now claims 224 KiB for the system's stage, and
the module stages stand above the whole of it —
settings at 0x78000, the feather at 0x7A000 (its
56 KiB claim ending where the paint feather's stage
begins, as before), the paint feather at 0x88000, all
below the firmware's own reserved ground. The EFI
doorman needed no move: it lays the system's segments
directly and stages no file. The full proof set below
was re-run on the moved stages.

Proven by `prove-stone26.sh`: a keeping disk prepared
with its Eastern card and one known note is booted;
the word `paint` opens the feather and the bench's
mouse **draws** — a Red cell, the Blue swatch, a Blue
cell — on the real pointer road; the word `files`
lists the note and **"A picture you painted"** beside
it, **decoded letter by letter**, and a press on the
picture's row opens it again in the paint window. The
disk's own bytes are then read: the header on sector
80 (its kept byte standing, its figure the Blue '2'),
the two drawn cells' color bytes standing in the
region on sectors 81 to 83, an untouched cell on the
canvas ground, and the settings card and the CNN3
header unharmed beside the new store. A **second
boot on the same disk** — nothing drawn yet in that
sitting — finds the files window listing the picture
still; the down arrow picks it, its foot is decoded,
and **Enter opens it in the paint window with its
cells decoded back against what was drawn**: the Red
cell Red, the Blue cell Blue, an untouched cell on
its ground, "Color: Blue" standing with the star on
the Blue swatch. The neighbouring proofs pass with it
— Stones 24, 19, and 25, the feather start fix, the
ISO proof, and, because the doorman's stages moved,
Stones 9 and 16, with Stones 15, 20, 21, and 23
beside them. Stone 22 passes too, its proof's own
reckoning of the files window's place updated for
the window's new height — the one measure this stone
changed — its ground check scanning the whole true
place exactly as before. (Two bench notes, kept
honestly. In this stone's regression run,
`prove-stone25.sh` once failed a single check — the
rest panel's "Restart" not decoding within its poll
in boot 2 — while the restart itself, the second
rise, and the kept note all stood in that same run;
the proof passed clean, whole, on its re-run, the
bench's reading race the earlier stones' notes also
record, not the system's. And `prove-stone17.sh`
stood intermittent on this bench throughout: it
passed whole, and in other runs its stick boot was
refused at the loader — "the disc could not be read
as its own" — a refusal reproduced the same way on
the unmodified baseline build, so the intermittency
is this bench's USB road, not this stone's stages;
the proof's shape audit passed in every run.)

Honest limits: one picture is kept — the paint
window's one canvas — not a gallery of them; a new
drawing writes over the kept one as it is drawn, press
by press. The keeping is the disk's CNN3-style store
of this system, in its own shape, as the notes are —
no other system would read it as a picture file. The
paint window and the files window are the face of
light's, as they have always been: on the text face
the picture still stands kept on the disk, but no
window there shows or opens it, and the word `paint`
is answered as it always has been there. And the
door's standing honesty is unchanged, for the keeping
as for the drawing: host and feather share one
privilege level and one memory, the card proves the
bytes match it and nothing more, and the host's
keeping trusts the cells the feather laid — it keeps
them verbatim, and reckons nothing of its own into
them but where they live.

### Stone 27 — Letting a note go

A kept note can be **let go** now — removed, in plain
words, from the files window and from the editor
window — and **nothing is removed without a plain-words
asking first**. Stone 15's honest limit ("there is no
erasing or editing of a kept note yet") is half retired:
editing came at Stone 21, and erasing comes here.

**In the files window**, while a note stands picked,
**"Let this note go"** stands in white at the foot's
right, beside "The note you picked:". A press on those
words — or **Enter while the note stands picked**, the
window's own acting key, as Enter on the picked picture
opens it (Stone 26) — opens the asking on the window
itself: **"Let this note go for good?"**, the note's own
words beneath it, and two choices, one to a row —
**"Yes, let it go"** and **"Keep it"**. **In the editor
window** the same words stand while a note stands picked
in its picking way (at its foot's right, beside the
keeping word) and while a note stands open in its
writing way (under "Press Enter to keep the note."); a
press on them opens the same asking there, over the same
store. A new note being written has nothing to let go,
and none is offered.

**The asking is built so Enter alone can never let a
note go:** it opens with **"Keep it" standing picked**.
The yes must be chosen on purpose — the up and down
arrow keys move the asking's pick and Enter does the
picked choice, or a press lands on a choice's row.
**"Keep it" leaves the note exactly as it was** — and so
do **Escape**, which stands in the asking's way as it
stands in the menu's and the rest panel's (it puts the
asking away and closes no window), and **closing the
window**, whose close mark puts the asking away with
it. While an asking stands, its window's list does not
pick and the editor's draft does not take letters: the
asking is the window's whole business until it is
answered or put away.

**The removal goes through the store's own path** — the
very `notesave` the editor's keeping writes through
(Stone 21), over the same page in the main body's
keeping. The notes after the let-go one move up a place
in the page, in their order; the place the last note
leaves is wiped in the page; and the page is written
through **twice** — once with the old count, so the
wiped place's sector is wiped on the disk too, and once
with the new count, so the CNN3 header and the standing
notes are the disk's truth. After a restart the let-go
note is gone from the files window and the editor alike,
the remaining notes stand whole and in their order, and
the raw bytes agree: a let-go note's sector no longer
reads as a kept note. No parallel store was invented;
the header on sector 64 and one sector to a note from
sector 65 are the whole of it, as they have been since
Stone 15. **A note kept only for the sitting is let go
the same way**, in the page alone — and so the files
window now **lists a sitting's notes too**, under their
honest heading ("Notes kept only for this sitting:"),
picked and let go there as the editor has always shown
them; with no notes at all its plain no-disk words stand
exactly as Stone 19 left them. The windows' asking
standings live in the pixel face's desk at 300 to 316,
beside the others'.

**One building note, in the open:** this stone's growth
carried the kernel's staged segment end from 203,181 to
219,902 bytes — the headroom under the BIOS doorman's
224 KiB claim (Stone 26) narrows from 26,195 bytes to
**9,474 bytes**. No stage moved: the claim still holds
the whole system with room to spare, and the full proof
set below was run on it as it stands. The next stone
that grows the kernel by more than that headroom must
move the stages again, the adoption's own remedy, and
say so.

Proven by `prove-stone27.sh`: a keeping disk prepared
with three known notes is booted; in the files window
a press on "Let this note go" opens the asking and its
words are **decoded letter by letter** — the question,
the note's words, the yes unpicked and "Keep it"
picked — and the **cancel paths are proven before any
removal**: a press on "Keep it" leaves all three notes
whole, and Escape after Enter opens the asking leaves
the first note whole at the window's foot. Enter, up,
Enter then lets the first note go (the second stands
first, whole, the third second); in the editor window
the third note is picked, its asking opened by a press
on the foot's words, and a press on "Yes, let it go"
lets it go. The disk's own bytes are then read: the
CNN3 header counts **one** note, its sector carries
"call billy about the roof" whole, the two let-go
notes' sectors are **wiped**, and the settings card
stands unharmed. A **second boot on the same disk**
finds the files window and the editor listing the one
remaining note and neither let-go one. A **third boot
with no disk at all** keeps two notes for the sitting,
lists them in the files window under their honest
heading, and lets the second go by keyboard with the
same asking. The neighbouring proofs pass with it —
Stones 19, 21, 26, 15, and the ISO proof, and Stone 22
beside them (the files window's place and height are
unchanged; nothing it reckons moved).

Honest limits: letting go is the two windows' — the
face of light's, as they are; the text face's word
`notes` still only shows the page, and no typed word
removes a note. In the editor's writing way the offer
is the pointer's (the draft owns the keyboard there,
as it always has); the picking way's offer is likewise
taken by a press, while the files window's asking is
reachable by pointer and keyboard alike — and in both
windows the asking itself is answered by pointer or by
arrows and Enter. A note let go is gone: there is no
bringing it back, which is exactly why the asking
stands in front of it and opens on "Keep it". The
picture in the files window is not a note and cannot
be let go here — clearing the paint canvas lets its
keeping go, as Stone 26 said.

### Stone 28 — Large print

The desktop's words can stand **larger** now, by a
choice in the settings window: a third choice stands
there, in plain words, set by clicking like the other
two — **"Words:"**, with **"Usual size"** and
**"Large"** one to a row, the standing one white on
blue with the pick mark, the window's own way. The
window grew by the rows the choice takes (sixteen
high now; its keeping word moved down by the same
rows, and nothing above it moved).

**How the scaling is done: a scale reckoning in the
face's own text path, not a second font.** The letter
cell's size in pixels stands in the pixel face's desk
at 320 — sixteen at the usual size, twenty-four at
large — and everything reads that one measure:
`pixbegin` reckons the face's grid from it (1024×768
holds sixty-four by forty-eight cells at the usual
size, forty-two by thirty-two at large), `pixglyph`
draws the one hand-drawn 8×8 font (`src/font.nifla`)
at twice size or three times size by it, every
window's painting lays its cells out by it, and every
pointer reckoning in the main loop — the settings
window's choice rows, every window's rows and close
marks, the menu, the rest panel, the drag's taking
hold and following — divides and multiplies by it, so
painter and pointer agree everywhere at either size,
the discipline the windows have kept since Stone 14,
now kept across a change of size itself. Switching
size in the window lays the new measure in the desk,
begins the face again on the new grid, lays the
windows at their first places there, and repaints the
desktop whole at once — the way switching time moves
the bar clock at once.

**The one exception, by its own standing rule: a
feather's cells are carried 1:1, never scaled** (the
feather window's discipline since Stone 14, the paint
window's since Stone 24). At large print the feather
and paint windows' frames and titles grow with the
words, and the windows stand as many large cells wide
as the carried panel needs — but the cells a feather
painted stand at sixteen pixels inside them at either
size, counted in pixels from the window's corner by
both the painters and the pointer's carried presses,
exactly where the cell reckoning has always put them.

**The choice is kept the way the chime is kept:**
on the fitted keeping disk's settings card (sector
8), which grows by one byte at its end — the size
byte, fifth on the card: 1 when the words stand at
their usual size, 2 when they stand large, and 0 when
no choice was ever kept there, so **a card laid
before this stone keeps the usual size**, as the
words always stood — Stone 20's chime-byte pattern,
followed exactly. It is read at boot in preference
order like the other choices (the disk's card over
the disc's standing), a click on a keeping disk
writes all three choices through at once, and the
typed time words and the resting's final
writing-through keep the size byte as they keep the
chime's. With no keeping disk the choice lasts for
the sitting, and the window says so the way it
already does for the other choices.

**One building note, in the open:** this stone's
growth carried the kernel's staged segment end from
219,902 to **224,274 bytes** — the headroom under the
BIOS doorman's 224 KiB claim (Stone 26) narrows from
9,474 bytes to **5,102 bytes**. No stage moved: the
claim still holds the whole system with room to
spare, and the full proof set below was run on it as
it stands. The next stone that grows the kernel by
more than that headroom must move the stages again,
the adoption's own remedy, and say so.

Proven by `prove-stone28.sh`: a keeping disk prepared
with an **old-shape card** (its size byte 0, as a card
laid before this stone carries) is booted; the word
`settings` opens the window and its new choice is
**decoded letter by letter** against the system's own
letter shapes ("Words:", "Usual size" picked, "Large"
unpicked); a press on the Large row repaints the
desktop at the large size, and the bar's title and
clock, the window's title, labels, choices, and
keeping word are **decoded letter by letter at the
new scale** — the decode is itself the measure of the
bigger words, and the bar stands **twenty-four pixels
tall** where it stood sixteen, its frame spanning
forty large cells. The welcome window is then
**dragged at the large size** and decoded at its new
place with its ground left plain; a press on the
chime-off row at the large size stands the chime off;
and the typing line's echo and an answer are decoded
at the large size. The disk's bytes are then read:
the card carries offset 59, chime byte 2, **size byte
2**. A **second boot on the same disk**, choosing
nothing, rises **large from the card** — title and
clock decoded at the large scale, both choices as
they were left — and a press on "Usual size" there
brings the usual size back at once (the card then
carries size byte 1, the chime byte still 2). A
**third boot on a fresh old-shape disk** rises at the
usual size, "Usual size" picked and the chime on, as
such a card has always behaved. A **fourth boot with
no disk at all** reads the plain sitting-only words
back at both sizes and clicks the words large for the
sitting. The neighbouring proofs pass with it —
Stones 8, 9, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22,
23, 24, 25, 26, and 27, the feather start fix, the
feather paint fix, the pointer trail fix, the
no-witness proof, and the ISO proof. (One bench note,
kept honestly: in this stone's regression run
`prove-stone8.sh` once failed a single check in one
boot and passed whole, every check, on each of two
re-runs — the bench's timing, of the kind the earlier
stones' notes record, not the system's; and Stone
20's own proof had its settings reckoning updated for
the one measure this stone changed — the keeping
word's row, which moved down with the taller window —
exactly as Stone 26 updated Stone 22's proof for the
files window's new height.)

Honest limits: large print lives on the **face of
light only** — the text face (fallback) stays exactly
as it is, as the windows themselves have always been
the face of light's. On the narrower grid the bar
holds the **clock alone** — the date and the title
cannot both stand beside it at this size, and the
word `time` still tells the date in full, as it
always has — and the invitation names the words that
fit, leaving the rest unnamed as it has always left
words it has no room for; every word still answers to
its name. The longest fixed lines (the welcome
window's verse among them) reach the grid's edge at
large size and are cut there, as any line is at the
face's edge; answers wrap at the narrower width, as
they always have at the grid they are given. A
dragged window's place is forgotten at a size switch,
as it is at a reboot: the windows return to their
first places on the new grid. And the settings window
at its standing place now reaches the desktop's foot
at either size — its keeping word stands on the
typing line's own row, and paints over it while the
window stands open, as the files window's foot has
always done at its place; typing paints the line
again, as it always has.

### Stone 29 — A verse window

A **seventh window** stands on the desktop now, titled
**Verse** in plain words, opened by the typed word
`verse` and by a new choice in the bar's menu. It
carries **a verse of Scripture**, standing whole in
the window with its reference named plainly under it
— the window is fifty-four cells wide at the usual
size, and the verse is wrapped by the window's own
painter at the window's width (fifty letters at the
usual size, thirty-six at large), so the whole verse
stands at **both print sizes** through Stone 28's one
scale measure, as every window's painting does. The
window keeps the windows' discipline entire: framed,
its close mark closes it, Tab brings windows forward
in their turn (seven now, the verse window last
before the round begins again), Escape closes it,
and it drags by its title bar.

**The kept set** stands in its own library,
`src/verses.nifla`, in the pattern of `src/rest.nifla`:
**twelve beloved verses in exact World English Bible
wording** — the wording the desktop already carries,
as the welcome window's Psalm 127:1 is WEB — each
with its reference: Genesis 1:1, Psalm 23:1, Psalm
46:1, Proverbs 3:5, Isaiah 41:10, Matthew 11:28, John
3:16, John 10:11, Romans 8:28, Philippians 4:13,
Hebrews 11:1, and 1 John 5:13. The wording is copied
from the World English Bible as published, never
paraphrased and never mixed with another translation.

**Which verse stands is reckoned simply, and in the
open:** when the window is opened, the day is counted
from the date the desktop itself shows — the true
clock's reading (Stone 7) turned by the kept time
choice, the same date the bar's clock and the word
`time` speak — as days since New Year's Day 1970, and
that count is taken around the kept set of twelve.
So a new day brings a new verse, and the same day
brings the same verse every time the window opens.
**Nothing is kept about which verse was seen** — no
mark is made on any disk, and the system makes no
claim to remember it. The bar's menu grew by the one
choice: its seven choices now stand Welcome, Feather,
Files, Settings, Editor, **Verse**, and Rest — Rest
moved down one row, and Stone 25's proof, which
presses Rest by its row, had its reckoning updated
for that one moved measure, exactly as Stone 26
updated Stone 22's proof and Stone 28 updated Stone
20's.

**One building note, in the open:** this stone's
growth carried the kernel's staged segment end from
224,274 to **234,640 bytes** — past the BIOS
doorman's 224 KiB claim — so the doorman's stages
were moved the way Stone 26 moved them, and the
doorman's header says so: the claim stands at
**256 KiB** now, and the module stages stand above
the whole of it (the settings at 0x80000, the feather
at 0x82000, its 56 KiB claim ending where the paint
feather's stage begins, the paint feather at
0x90000), all below the firmware's own reserved
ground. The headroom under the new claim is
**27,504 bytes**.

Proven by `prove-stone29.sh`: the disc is booted
twice with no disk fitted, the bench clock pinned at
2026-11-15T00:00:00 on the world's standard time —
with the disc's Eastern choice the desktop's date is
November 14, 2026, a count of 20,771 days, which
taken around twelve stands at the twelfth verse,
**1 John 5:13**. In the first boot the word `verse`
opens the window and the verse standing in it is
**decoded letter by letter** against the system's own
letter shapes, its wrapped lines joined back into the
verse's **exact WEB wording**, its reference decoded
under it; Tab brings the welcome window forward, the
word brings the verse window forward again, Escape
closes it; the bar's menu is opened and its **seven
choices decoded**, a press on the Verse choice opens
the window again, and a press on its close mark
closes it (38 checks across the two boots). In the
second boot the settings window's Large row is
pressed, and the same verse stands whole in the
window at the **large size**, wrapped at the narrower
width, decoded letter by letter at the large scale.
The neighbouring proofs pass with it — Stones 14, 23,
25 (with its updated reckoning), and 28, the feather
start fix, and the ISO proof, which boots the shipped
disc itself through the moved doorman.

Honest limits: the verse is reckoned **when the
window opens** — a window left open across midnight
keeps the verse it opened with until it is closed and
opened again, and nothing anywhere records that any
verse was seen. The set is **twelve verses, fixed**:
there is no "another verse" choice — the day's
turning is the choosing, as it is stated above. If
the machine gives **no true clock reading** at all,
the first verse of the set stands (Genesis 1:1) — the
reckoning says so plainly rather than pretend a date
it does not have. And the verse window lives on the
**face of light only**, as every window does: on the
text face the word `verse` is answered in plain
words — "This face has no windows to open."

### Stone 30 — A calculator feather

A third feather, and the first that reckons: a real
working calculator, a guest program written in Nifla
(`src/calculator-feather.nifla`), built with the bare
guest/feather toolchain like its sisters, riding the
disc as its own module — `calc.fea`, a **fourth
module** beside the settings, the welcome feather,
and the paint feather — and received through the
same door, by the same card and the same reckoning,
as every feather. Both doormen grew to hand it over:
at the BIOS door the paint feather's stage claim
stands at 32 KiB (0x90000) and the calculator stages
above it at **0x98000**, its 32 KiB claim ending at
0xA0000 where the firmware's reserved ground begins,
with a fourth entry in the module table; at the EFI
door the doorman reads `\boot\calc.fea` the same way.
The kernel's first-breath lift routes the fourth
module by the name on its card, as it routes the
paint feather; the name only routes — each feather
is still let in by its own card's reckoning at the
door, or not at all.

The word **`calculator`** opens its window — title
**Calculator** — and the bar's menu gains the choice
with it: the menu stands at **eight choices** now,
Calculator the seventh and Rest last, and the proofs
that decode the menu (Stones 25 and 29) moved with
it, as they have each time the menu grew. The window
keeps the full discipline of its sisters: framed,
titled, close mark, forward and Escape and dragging,
Tab cycling eight windows, right at both print sizes
with the carried cells at sixteen pixels.

The contract's shape is Stone 24's, **unweakened**,
and it is stated plainly, as Stone 24 stated its
finding: a feather cannot receive live pointer input
while it runs — each visit is one synchronous call,
one number in, the painted cell block, one number
back — and **every visit runs the full card parse
and FNV-1a-64 reckoning before anything is laid at
the doorstep**. So the person drives the calculator
the way Paint is driven: the host carries each press
of its painted keys across the desk as a fresh,
checked visit — the gift 1000 plus the press's row
times 100 plus its column, in the painted cells' own
reckoning — and the feather itself reckons what the
press means. Its standing lives where Paint's canvas
lives: **in the painted cells**, in a row the window
never shows — the sum's size laid byte by byte in
base 256 with its sign beside it, the number being
typed the same way, the working waiting, and the
rest of the standing — held by the host between
visits, and read back by the feather at the next
visit's start. The sum is therefore truly kept
across visits, not remembered by the host: the host
reckons nothing of what a press means.

Its face is plain: an invitation — "Press the keys
to reckon a sum." — the sum's line standing black on
light gray, the figure keys white on blue, the
workings' keys white on purple and named in plain
words — **Add**, **Take away**, **Times**, **Share
out** — Equals white on green, and Clear white on
red. The line shows the standing as it grows ("12",
"12 add", "12 add 3"), and Equals paints the
answered line whole ("12 add 3 is 15"). A working
taken up against a standing reckoning reckons that
reckoning first; Equals with no second number uses
the sum as its own; a figure pressed after an
answered sum starts a new reckoning; Clear starts
again.

Honest scope, stated exactly: the calculator reckons
in **whole numbers**. A number being typed holds at
most **six figures** — further figure presses are
let go. An answer's size is held to
**999,999,999,999**; a sum past that is answered
**"That sum is too big."** and the next figure
starts fresh. Sharing out answers **whole, with the
remainder named** — "10 share 3 is 3, 1 left over" —
the remainder reckoned on the numbers' sizes, so it
is never below nothing; a sum below nothing is
carried honestly ("5 take 9 is -4"). Sharing out by
0 is checked **before any division is tried** — a
division by nothing would fault the machine — and
answered in plain words: **"Cannot share out by
0."** Never a crash.

And the honest limit of the road, in the open: the
desktop's **typing line cannot reach the feather**.
Typing speaks to the host, and no road in the
contract carries typed figures across the desk — so
the calculator is driven by presses on its painted
keys, as Paint is driven by presses on its canvas,
and not by typing on the line. On the text face the
word `calculator` is answered in plain words, as its
sisters are: "This face has no windows to open."

Proven by `prove-stone30.sh` (60 checks): the disc
is booted at the BIOS door, the word `calculator`
opens the window, the door's plain-words line says
the feather visited, its invitation and its keys'
names and colors are **decoded letter by letter**
off its painted cells, and then real pointer presses
on its painted keys work real sums, the sum's line
**decoded off the feather's cells after each press**
— 7 add 5 is 12; 9 take away 4 is 5; 5 take away 9
is -4; 6 times 7 is 42; 10 share out 3 is 3, 1 left
over; a Clear after each; and 5 share out 0 answered
"Cannot share out by 0.", the machine still
standing. Escape closes the window; the bar's menu
is opened, its **eight choices decoded**, a press on
the Calculator choice opens the window again, and a
press on its close mark closes it. The neighbouring
proofs pass with it — Stones 23, 24, 25 (with its
moved Rest reckoning), and 29 (with its grown menu),
the featherpaint proof, the ISO proof, and the
no-witness proof, the loaders and the disc having
changed under them all.

### Stone 31 — A help window

A **ninth window** stands on the desktop now, titled
**Help** in plain words, opened by the typed word
`help` and by a new choice in the bar's menu. It
explains how Cardnull works — every window and every
word, plainly, the way you would explain it to a
neighbor: what each window is (Welcome, Feather,
Files, Settings, Editor, Paint, Verse, Calculator,
and Help itself), what the typed words do (`hello`,
`time`, `memory`, `clear`, `feather`, `files`,
`settings`, `editor`, `paint`, `verse`, `calculator`,
`help`, `welcome`, `note`, `notes`, `setup`,
`eastern`, `utc`, `chime`, `usb`, and `rest`, with
`shutdown` and `restart` named under the resting),
how to move windows, open the menu, and rest the
machine. The window keeps the windows' discipline
entire: framed, titled, its close mark closes it,
Tab brings windows forward in their turn (nine now,
the help window last before the round begins again),
Escape closes it, and it drags by its title bar. The
bar's menu grew by the one choice: its nine choices
now stand Welcome, Feather, Files, Settings, Editor,
Verse, Calculator, **Help**, and Rest — Rest moved
down one row, and the proofs that decode the menu or
press Rest by its row (Stones 25, 29, and 30) had
their reckonings updated for that one moved measure,
exactly as each earlier menu growth moved them.

**The words themselves** stand in their own library,
`src/helpwords.nifla`, in the pattern of
`src/verses.nifla`: **five short pages of eleven
lines each**, shortened for a window from this
README's own telling, and every claim in them true
of the shipped system — each line checked against
the stones' sections above as it was written. The
window is fifty-four cells wide at the usual size
and forty at large, and **every line is at most
thirty-six letters** — the window's inner width at
the large size — so no line is cut at either print
size, through Stone 28's one scale measure, as every
window's painting reads it. **The pages are turned
two ways:** a press on the window's foot — its plain
turning word stands at the foot's right, **More**,
or **First page** on the last page, which returns to
the first page, with the foot's left naming the page
that stands ("Page 1 of 5") — and the **up and down
arrow keys** while the window stands forward (down
turns forward, as the foot's word does; up turns
back, and stands still on the first page). Opening
the window always stands its first page in it. Its
standing lives in the pixel face's desk at 360 to
372, beside the others' — and the desk grew to 384
bytes to hold it.

**One building note, in the open:** this stone's
growth carried the kernel's staged segment end from
247,106 to **260,128 bytes** — the headroom under the
BIOS doorman's 256 KiB claim (Stone 29) narrows from
15,038 bytes to **2,016 bytes**. No stage moved: the
claim still holds the whole system with room to
spare, and the full proof set below was run on it as
it stands. The next stone that grows the kernel by
more than that headroom must move the stages again,
the adoption's own remedy, and say so.

Proven by `prove-stone31.sh` (120 checks across two
boots): the disc is booted twice with no disk fitted.
In the first boot the word `help` opens the window
and **every page's eleven lines are decoded letter
by letter** against the system's own letter shapes
and compared against the kept help words — the pages
turned by the down arrow and by presses on the
window's foot, the foot's standing and turning word
decoded as they change, First page returning to the
first page, and the up arrow on the first page
turning nothing; Tab brings the welcome window
forward, the word brings the help window forward
again, Escape closes it; the bar's menu is opened,
its **nine choices decoded**, a press on the Help
choice opens the window again, and a press on its
close mark closes it. In the second boot the
settings window's Large row is pressed, and the
first two pages stand whole in the window at the
**large size**, decoded letter by letter at the
large scale, the second reached by the down arrow.
The neighbouring proofs pass with it — Stones 14,
23, 25 (with its moved Rest reckoning), 28, 29 and
30 (with their grown menus), the feather start fix,
and the ISO proof.

Honest limits: the help window lives on the **face
of light only**, as every window does: on the text
face the word `help` is answered in plain words —
"This face has no windows to open." The words are
**five fixed pages**: there is no searching them and
no asking them questions — they tell the system's
working as it stands at this stone, and a future
stone that changes a window or a word must change
these words with it, as the menu's growths have
changed the proofs. And the telling is shortened
for a window, as its heading here says: the full
account of each window and word stands in the
stones' sections above, and the window's plain
lines point a neighbor truly, not exhaustively.

### Stone 32 — Ears on the modern USB road

A third road for typing. `src/xhcikey.nifla` is a
second USB host driver written in Nifla, standing
beside the UHCI driver of Stone 6 in the same pattern
— its whole estate in one desk of bytes the main body
hands it — but speaking to a wholly different
controller: an **xHCI**, the eXtensible Host
Controller of the USB 3 years, found on the PCI bus
by its class numbers (serial bus 0x0C, USB 0x03,
xHCI 0x30). Where the UHCI road speaks through I/O
ports, this controller is reached through its
**memory door** — the address its card names (its
BAR) — so the driver reads and writes its registers
as memory, and first lays the page-table reach to
the door's gigabyte quarter when that quarter stands
above the waking map, the very reckoning the face of
light's pixmap lays for its screen (the bench's door
stands at 0xFEBF0000, in the screen's own quarter).
The raising stills the controller, resets it, and
sets it walking with the fields the standard
prescribes: the device context list, a command ring,
one event ring with its table (polled, as every road
here is polled — no interrupts are taken), and the
run word. Each port is then asked in turn whether
anything stands on it; anything standing is reset
(the warm door for a super-speed standing, the plain
door for the rest), and the first device that wakes
as a keyboard is taken.

The waking itself follows the modern road's own
order: the controller is asked for a device place
(its Enable Slot order), the device is addressed
with its control door (the Address Device order —
the control door's packet bound first guessed from
the device's speed, then learned truly from the
description's own seventh byte and re-valued by the
Evaluate order when the guess stood wrong), its
whole arrangement is read descriptor by descriptor
until a boot keyboard's interface is found **by the
same declared numbers the UHCI road reads** (the
HID class 3, the boot subclass 1, the keyboard
protocol 1) with its inward interrupt door, that
door is arranged with the controller (the Configure
Endpoint order), the arrangement is set, the
keyboard is set to its boot manner, and its report
door is armed with one plain transfer block. The
main loop then reads the controller's event ring
once a pass: when the keyboard's door answers, the
report is read and the door armed again, and the
report's presses are turned into the same make codes
every road speaks **by the UHCI library's own
translation** — so all roads feed the one typing
line, and the shift keys and Caps Lock are resolved
by the one shared standing in the main body, exactly
as Stone 12 settled for both roads then standing.
When a keyboard is ready on this road the desktop
says so at boot ("A USB keyboard is ready on the
modern USB road."), and the word `usb` reports this
road's standing in its own line beside the UHCI
road's, with **its own count** of the keys it has
brought.

**The hearing order, stated plainly:** the loop asks
the PS/2 road first, then the UHCI road, then the
modern road — so when more than one USB keyboard
stands ready, the first road in that order with a
key waiting is the one heard that pass; in practice
the UHCI road, asked first, is the one the loop
hears when both carry keyboards. Both USB roads may
stand ready together; neither disables the other,
and neither disables the PS/2 road. With no xHCI
controller, or a controller but no keyboard on it,
the desktop comes up exactly as before and the other
roads carry on — the raising's every wait is
bounded, and a controller that will not raise leaves
the road quiet and the desktop unbothered.

**Which USB this covers, plainly, as it now
stands:** the UHCI companion road of Stone 6 (in
UTM, the **USB 2.0** arrangement, whose keyboards
stand on UHCI companions) and now the xHCI road (in
UTM, the **USB 3.0** arrangement) are both covered. A
**standalone EHCI controller is still not covered**:
a machine offering only an EHCI host and no UHCI
companion would find no controller either driver
speaks, and the PS/2 road would carry typing alone.
One building measure, in the open: this stone's
growth carried the kernel's staged segment end from
260,128 to **285,795 bytes**, past the BIOS
doorman's 256 KiB claim — so the claim was raised
the established way, to **320 KiB**, and the module
stages moved above the whole claim: settings at
0x90000 (a 2 KiB claim), the feather at 0x90800
(6 KiB), the paint feather at 0x92000 (8 KiB), and
the calculator feather at 0x94000 (16 KiB, ending at
0x98000). Above the raised claim only 64 KiB stand
before the firmware's reserved ground, so the
modules' claims stand at their tight measures now,
each with room over its file as it stands; the
headroom under the 320 KiB claim is 41,885 bytes.
The EFI doorman was checked and needed no move: it
stages no file — it reads the system and its modules
from its partition directly to their row at
0x300000 — so no claim of its own stands to grow.

Proven by `prove-stone32.sh`, three boots, all PASS
(16 checks): with an xHCI controller (the bench's
`qemu-xhci`) and a USB keyboard on it, the modern
ready word stands on the desktop, a shifted word
stands capital on the typing line, the `usb` word's
count for the modern road reads **10** — the ten
presses of the typed words and their Enters, carried
by the modern road itself (the count is this road's
own; no other road can raise it) — Caps Lock makes
its capitals by its usage, and small letters answer
again when it is turned off. With the controller but
no keyboard, and with no controller at all, the
desktop comes up unbothered, the PS/2 road answers
as always, and `usb` answers plainly that no USB
keyboard is plugged in. The neighbouring proofs pass
beside it: Stones 6, 12, 18, and 9, the ISO proof,
and the no-witness proof, all on the same build with
the doorman's stages in their new places.

Honest limits: the road is proven on the bench's
controller in the shape the bench offers it — QEMU's
`qemu-xhci` (its capability words read on the bench:
sixty-four device places, eight ports, no scratch
pages asked, the thirty-two-byte context size), with
the keyboard standing at **high speed** on one of its
ports. The driver honors the other context size (64)
and up to four scratch pages in its layings, but
those shapes are **not proven** here, and neither is
a keyboard that itself stands at super speed — the
warm reset door for one is laid, untested by any
device the bench has. A memory door whose high word
is not zero (a 64-bit door standing above the
four-billion line) is passed by, as beyond this
system's present reach, and a controller that does
not walk by the four-thousand-byte page measure
leaves the road quiet, said in its standing rather
than guessed at. One keyboard is woken, the first
that answers; a keyboard standing **behind a hub**
is not woken — no hub is spoken to on either USB
road. A USB mouse on this road is not spoken either:
the pointer remains the PS/2 mouse of Stone 13. And
the road polls its event ring once a pass of the
loop, as the UHCI road polls its door — a key is
heard at the loop's own pace, not an interrupt's.

### Stone 33 — The glass face

The desktop's face, remade as glass. The look Tyler
named is the glass desktop of the Windows 7 years —
but nothing here is Microsoft's: no artwork, no
assets, no borrowed pixels. Every part of the glass
is drawn by Cardnull's own code in Cardnull's own
hand, the style evoked and the making wholly ours,
in the drawing library (`src/pixface.nifla`) and the
main body (`src/cardnull.nifla`).

**The bar stands at the foot now.** It left the top
of the screen and stands two letter rows tall at the
bottom, glassy: a pale sheen band across its upper
part, a mid-glass band under it, a calm blue-green
tint at the seam, and the bar's own blue carrying
its name and its clock on the lower row, where they
have always stood in their colors. The name stands
at the lower row's left, just right of the button;
the clock stands at the right as it always has, with
the date beside it as the size allows — Stone 28's
large-print rule for the bar stands unchanged.

**A round start button stands at the bar's left,
carrying the Cardnull cardinal.** The bird is a
small bitmap in the drawing library, hand-drawn in
the pattern of the font's own letter shapes: a
twenty-four by twenty-four reckoning of the
stained-glass cardinal from Cardnull's own logo —
the crest, the black mask with its white eye, the
orange beak, the gold wing, the long tail — in deep
red and bright red, gold, beak orange, and the dark
lead color standing for the leaded divisions
between the glass. It is drawn at the same honest
size at both print sizes, on a glass disc of its
own: a soft shadow, a lead rim, deep blue-green
glass, and a sheen gathered at its upper left.
**The button, and only the button, opens the
menu** — the Stone 23 rule "a press on the bar
opens the menu" narrowed to the button itself, as
the stone ordered: a press elsewhere on the bar is
a press on the desktop and opens nothing. The menu
rises UP from the button, its foot standing on the
bar's top edge; its nine choices, their order (Rest
last), and their behavior are unchanged, and Escape
still dismisses it and closes nothing.

**The windows wear glass too.** Every window's
frame is drawn with rounded corners — the corner
pixels are left to the ground beneath, said
plainly: a press on a rounded corner's missing
pixel is a press on the desktop beneath it, not on
the window. A gentle sheen band runs across the
title bar's upper part, a blue-green tint strip
stands at the title's foot, and a soft dark shadow
falls five pixels along each window's right and
bottom edges, clipped so it never paints across
the bar. The washes that clear a window's ground
reckon the shadow's reach with the window's own, so
the ground a window vacates stands whole again,
shadow and all — and the pointer's save and restore
of its whole footprint is untouched, so the arrow
still leaves the glass desktop pixel-for-pixel as
it found it.

**Everything underneath works as it did.** Windows
now stand ABOVE the bar: their first places are
reckoned through the same shared measures as
always, and the taller windows' first places rose
to clear the bar's two rows — at the usual size the
files window stands at row 31, settings and help at
row 30; at large print, files at 15, settings and
help at 14, the editor, paint, and calculator at
16, the verse at 18. Dragging by the title bar
clamps a window whole on the desktop above the bar.
The typing line stands one row above the bar. One
help line changed its words with the face: the help
window now says "The round button opens the menu."
where it said "Press the top bar for the menu."

**One honest limit:** the glass lives on the face
of light only. The text face — the fallback the
doorman falls back to when no picture screen is
granted — keeps its own face, as it was; it did not
grow glass.

One building measure, in the open: the glass
drawing carried the kernel's staged segment end
from 285,795 to **294,371 bytes**, still under the
doorman's 320 KiB claim — the headroom under the
claim is **33,309 bytes**, and no stage moved.

Proven by `prove-stone33.sh`, two boots, all PASS
(72 checks): with no disk, at the usual size, the
bar's bands stand sampled at the screen's foot; the
button's cardinal stands proven in its own colors
and shape — lead at the crest, the white eye, the
orange beak, the gold wing; the welcome window's
rounded corner leaves its corner pixel to the
desktop while its frame stands beside it, and its
shadow stands along its right and foot; a press on
the button opens the risen menu and all nine
choices decode letter by letter; the menu's Files
choice opens the files window at its new place,
glass title and shadow standing; the window is
dragged by its title bar and decoded at its new
place, its foot's shadow with it, and the ground it
vacated stands plain; its close mark closes it; the
pointer is carried across the bar, the button, and
a window's shadow and home again, and the whole
desktop — the clock's own ground left out, as time
honestly passes there — stands pixel-for-pixel as
it was found; Rest opens from the menu and Stay
puts the panel away; Escape dismisses the menu and
closes nothing. At large print, from a disk whose
card carries it: the bar stands at the foot in its
large bands, the cardinal stands on the large
button, the menu rises at its large place with all
nine choices decoded, and the files window opens at
its large first place.

The bar's move and the windows' new first places
moved pixels that older proofs read, and those
proofs were updated to the new geometry with the
same letter-by-letter discipline — no check weakened
and none deleted: `prove-nowitness.sh` and
`prove-stone9.sh` (the bar's samples, the title's
band, the typing echo's band, and the clock-diff
region moved to the foot; Stones 16 and 17 ride the
same scenario and pass with it), `prove-pointertrail.sh`
(its whole-desktop difference now leaves out the
bottom bar's clock ground instead of the top bar's),
`prove-stone19.sh` and `prove-stone26.sh` and
`prove-stone27.sh` (the files window's first place,
row 31; Stone 27's editor readings split onto the
editor's own row, 32, which did not move),
`prove-stone20.sh` (the settings window's first
place, row 30, and the bar clock read at the foot),
`prove-stone21.sh` (the files window's rows read one
above the editor's), `prove-stone22.sh` (the files
window's place and the drag's target row, 21; its
vacated-ground reckoning now leaves out the windows'
own shadows, which are the face's paint, not
remnants — the same reckoning Stone 33's own proof
makes), `prove-stone23.sh` (the menu risen at row
37, opened from the button; its nine choices now
decoded, where the proof once decoded five),
`prove-stone25.sh` (the menu at row 37 opened from
the button, Rest's row the typing line's own row,
and the second boot's bar sample at the foot),
`prove-stone28.sh` (the bar's title and clock read
at the foot at both sizes, the settings window's
places at rows 30 and 14, the Large press and the
chime press at their new rows, the typing echo at
row 29 at large print, and the settings frame's span
check now reading the window's shadow past its right
edge), `prove-stone29.sh` (the menu opened from the
button, its choices at rows 37 onward; the verse
window's large place at row 18 and the settings
places), `prove-stone30.sh` (the menu opened from
the button, the Calculator choice at its risen row),
and `prove-stone31.sh` (the help window's places at
rows 30 and 14, the menu opened from the button, and
the help page's own line read in its new words, "The
round button opens the menu."). The full suite passes on the glass build — every
proof green but Stones 1 and 2, spoken of next.
Stones 1 and 2 fail on this bench on the unmodified
Stone 32 build too — checked against the stashed
baseline before any blame was laid — so they stand
as they stood: pre-existing bench failures in the
text-screen proofs, untouched by this stone and
reported in the open rather than repaired under its
name.


### Stone 34 — The drag that no longer flickers

The first of the four glitches Tyler witnessed in
UTM on November 16, 2026, answered at its root:
"when i move windows it flickers the windows."

**The mechanism.** A drag moved its window one cell
at a time, and every step called the whole-desktop
repaint: every closed window washed to black, every
open window redrawn whole — frames, glass, text and
all — straight into the picture screen, with no back
buffer anywhere. Many times a second, windows that
had nothing to do with the move were washed and
redrawn in front of the user's eyes. That
wash-and-redraw shimmer was the flicker. The bench
reckoned it too, in the runtime's own loop passes:
one six-step drag of a window cost 11,765 passes,
nearly all of them repainting untouched windows.

**The fix is scope, not speed.** A drag now repaints
only the road the window travelled — the ground it
left and the ground it took, taken as one stretch of
letter cells — and, within that road, only the
windows whose places touch it. The road is washed
bare, then its windows are painted in the standing
order the whole-desktop repaint has always used
(closed fellows washed in window order, open fellows
drawn in window order, the forward window last), so
the road's final pixels are exactly what the old
repaint would have laid there — the desktop's final
state is unchanged, pixel for pixel. A window
outside the road is never washed and never redrawn,
so it cannot flicker. Two honest edges are kept: an
open window standing where a closed fellow's wash
will fall joins the repaint (the wash would rub a
hole in it that nothing repaints), and while the
start menu or the rest panel stands open — both
paint over everything in their own words — the
whole-desktop repaint keeps its say.

The reckoning stands in `paintregion` in
`src/cardnull.nifla`, beside `paintwindows`. The
road and the window being painted travel through
the desk (its ledger at 384 to 403 in
`src/pixface.nifla`; the desk stands 404 bytes now),
because the machine's registers are already full
with a repaint call's three blocks — the same road
the paint cells' block has always taken. A lone
window's six-step drag now costs 3,685 loop passes,
under a third of the old road's 11,765; a drag whose
road honestly holds several windows costs what
those windows cost, and no more.

Proven by `prove-stone34.sh`: the welcome window is
dragged across a populated desktop while every pixel
below it is hashed — mid-drag, button still held,
the bystanders stand pixel for pixel untouched, and
the drag's loop passes are read out of the guest and
reckoned; the files window is then dragged across
the verse window and back, the crossed window
standing repainted behind it and decoding whole once
brought forward again. The drag proofs of Stones 22,
29 and 33, the pointer-trail proof, and the
no-witness proof pass as they did. As with every
fix here, this is bench-proved; the witness that
counts is Tyler's own in UTM, still to come.


### Stone 35 — The press that no longer flickers the desktop

The second of the four glitches Tyler witnessed in
UTM on November 16, 2026, answered at its root:
"when i paint with multiple windows, all the windows
flicker."

**The mechanism.** Every visit to a feather — the
paint feather above all, which is visited once per
pointer press on its canvas — was bracketed by two
whole-desktop repaints: one as the press landed, in
the pointer's reckoning, and one as the visit was
received. Windows that had nothing to do with the
press were washed and redrawn twice per press,
exactly the wash-and-redraw shimmer of Stone 34,
now keeping time with the painting hand.

**The fix is the same scope, carried to the
visits.** Stone 34's region road now serves the
feather visits too. The press's own repaint and the
receiving's repaint each lay the road over the
visited window alone — widened, when the press
brought a different window forward, to the window
it took the forward place from, whose title bar the
coming-forward repaints in behind colors; and
widened once more, when a disk is keeping the
picture, to the files window, whose list the
keeping can change. Within the road the repaint
keeps Stone 34's standing order, so the road's
final pixels are exactly what the old repaint would
have laid there. A window outside the road is never
washed and never redrawn, so it cannot flicker.
Openings still repaint as openings always have —
the receivings owe only their own window's ground.

The bench reckons the change in the runtime's own
loop passes, on a full desktop with every window
standing open. A press on the calculator's key:
5,201–5,413 passes on the new road, against
5,961–6,966 measured for the old. A press on the
paint canvas: 12,809–12,873, against 13,707–14,706.
The saving is the two bystander repaints that no
longer happen; the visit itself — the feather's own
work, and its window's own redraw — is most of what
remains, and is honestly still there.

Proven by `prove-stone35.sh`, in two boots (on this
bench a second pointer press after a feather-visit
press is not reliable — the emulated pointer's
button keeping desyncs across a long visit — so
each boot makes one press, the way a person makes
one at a time): a calculator press on a full
desktop reckons its 7, a canvas press paints its
cell Red, the welcome window's every pixel stands
hashed and exactly as it stood after each press,
and the presses' loop passes are read out of the
guest and reckoned against the old road's measures.
The calculator, paint-keeping, glass-face, dragging,
pointer-trail, and no-witness proofs pass as they
did. Bench-proved, as every fix here; the witness
that counts is Tyler's own in UTM, still to come.


### Stone 38 — The desktop at the rising

Tyler's steering, November 18, 2026: "make a real
desktop gui like windows 7 or Mac OS for cardnull
instead of being in shell at start up." Until now
the machine woke to its console standing on the
desktop's ground, the typing line and its answers
laid below the windows on the face itself. The
machine now wakes to the desktop alone.

**The console lives in a window.** The terminal
window — the tenth window — stands open at the
rising with its prompt at its foot, and the typing
line and the kept answers live inside it, painted
from the same keeping block they always used.
Closed, it is raised again by the first keystroke,
as the typing line was always the first thing a
keystroke reached; the word 'terminal' brings it
forward, and Escape closes it as it closes every
window. Down the desktop's left edge stand eight
icons — Files, Editor, Paint, Calculator, Verse,
Help, Settings, Terminal, in the order Tyler named
them — each a small picture with the window's own
plain name beside it, and a press on an icon opens
its window, as the start menu's choices and the
typed words do. The words themselves are
unchanged: what a person types is answered in the
terminal, and the words that open windows open
them still.

**The completion sweep.** The stone was built on
November 18 and left standing while the language's
loop guard was re-counted (Nifla Stone 33, which
also cures at the root the paint and calculator
freezes Tyler witnessed — the old Stones 36 and 37
needed no work here). Completed November 19: every
early proof suite was run under the desktop world.
The suites for Stones 3–8, 12, and 18 pass as they
stood (Stones 10 and 11 keep no proof scripts).
Where a suite assumed the shell-at-boot world, its
checks were re-aimed at the places the named
things now stand — the answers inside the terminal
window, the feather reached by the start menu's
Feather choice as the word 'feather' reaches it —
the checks themselves unweakened: Stones 9, 13,
14, 15, and 24, and Stone 16 with them, which
rides on Stone 9's scenario.

Stone 28's one failing check was answered at its
root. At the large size, a terminal answer's first
letters never reached the screen, though the kept
block held the whole line and the tail stood
plain. The loss was pinned to the woven pass in
the terminal row's painting, which laid each
cell's paper and then its letter, cell by cell;
the row is painted in two passes now — the paper
across the whole row first, the letters after —
and the line stands whole at both sizes.

The stick proof's structure checks pass as they
did; its one USB boot proves intermittent on this
bench — for the Stone 35 image as for this one,
the loader's refusal landing at a different
sector from boot to boot — which is the bench's
emulated USB road, not this stone's doing; the
same image boots as a disc every time.

Proven by `prove-stone38.sh`, in four boots and
nineteen checks: the boot arrives at the desktop
itself with no shell face before it, the icons
stand named down the left edge, the terminal
stands open with its prompt at its foot, a press
on an icon opens its window, a typed word's answer
stands inside the terminal, the word 'files'
typed there opens the files window as it always
has, and closing the terminal and typing raises
it again with the answer inside. The Stones 28,
15, 24, 29, and 30 proofs pass with it, and the
early suites as recorded above. Bench-proved, as
every fix here; the witness that counts is
Tyler's own in UTM, still to come.

### Stone 39 — The bar shows the open windows

GUI completeness II, in the ladder planned
November 18, 2026: the desktop had its windows,
its icons, and its menu — but the bar at its foot
said nothing about which windows stood open, or
which one stood forward, except what a person
could see of the desktop itself. The bar tells it
now.

**Presence chips.** The bottom bar — the glass
face of Stone 33, with its round cardinal start
button — carries one plain-words presence chip to
each of the eight windows a person opens and
closes: Files, Editor, Paint, Calculator, Verse,
Help, Settings, Terminal — the names the desktop
already uses, in the icons' order of Stone 38.
The front window's chip stands white on the bar's
blue, as its title bar stands blue; a window
standing behind stands white on light gray, as
its title bar stands gray — the chip tells at the
bar what the title bars tell on the desktop. The
welcome and feather windows keep no chip: they
are the desktop's own first furniture, standing
open from the rising under their title bars at
the desktop's heart, and the chips are for the
windows the icons, the menu, and the typed words
open and close.

**The laying.** The chips are laid along the
bar's upper row from its second cell (the start
button stands in the first two), one blank cell
between chips; when the upper row fills, the
laying goes on at the lower row's middle ground,
from its tenth cell (the bar's name stands in the
eight before it) to where the clock's ground
begins, so no chip ever stands under the button,
the name, or the clock, and the clock's own
redrawing at every tick can never rub one out.
At the usual size the eight names — fifty-one
letters and seven blanks — stand along the upper
row together; at large print, whose bar holds
forty-two cells, the row fills and the last chips
stand on the lower row, as the proof's fourth
boot shows. The laying is reckoned once
(`chipplace` in `src/cardnull.nifla`), and the
painter and the pointer's pressing both read it,
the discipline the icons and windows have kept.
The chips are painted at the end of every whole
repaint — every opening, closing, and
coming-forward — and again after the few region
repaints that move the forward place (the feather
windows' presses and the welcome feather's
visits, Stones 34 and 35's road); the bar's own
ground under the chips is first laid as the bar
itself stands (`pixchipground` in
`src/pixface.nifla` — the sheen bands above, the
tint and blue below), so a closed window's chip
leaves no plate behind and the chips that remain
pack from the row's beginning again. No new desk
standing was needed: the chips read the windows'
standing the desk already keeps.

**Raising.** A press on a chip raises its window
to the front, exactly as a press on the window
itself does — and by the same economy: the
raising repaints by the region road of Stones 34
and 35, the stretch holding the raised window and
the window it takes the forward place from, whose
title bar the coming-forward repaints in behind
colors, and the chips are painted again, for the
front chip's blue has moved. No other window is
washed or redrawn. A press on the front window's
own chip is the chip's still: the window already
stands forward, and nothing is repainted. No chip
minimizes, and no chip opens a closed window —
presence and raising are the whole of the stone.

**One latent fault of the baseline, found and
recorded.** This stone's first proof order opened
every window in one boot, and the machine reset:
on the Stone 38 baseline, in this bench's present
build, the help window and the calculator's
opening visit together reset the machine, in
either order (help then calculator, calculator
then help). It was reproduced on a pristine
Stone 38 tree built with this toolchain — no
Stone 39 code anywhere in it — so it is a latent
fault of the baseline, not of this stone, and it
is not this stone's to fix. The proof therefore
never asks the two to stand together: the help
window's chip is proved in boots 2 and 4, the
calculator's in boot 3, and every other pairing
stands together freely. The fault is recorded
here so a later stone can take it up with its
eyes open. (The same bench note applies to
`prove-stone34.sh` and `prove-stone35.sh`: their
harnesses read the runtime's per-run guard count
(`__guard_passes`), which the current toolchain
no longer lays in the kernel — the per-loop guard
of Nifla Stone 33 keeps a depth (`__guard_depth`)
instead — so both harnesses stop at their setup
on the baseline and on this build alike, before
any system code runs. Their scenarios were not
weakened or re-aimed by this stone; the reckoning
they read is the language's to restore.)

**The building number.** This stone's growth
carried the kernel's staged segment end to
**317,462 bytes** — 10,218 bytes under the BIOS
doorman's 320 KiB claim, no stage moved.

Proven by `prove-stone39.sh`, in four boots and
seventy-six checks: at the rising the bar carries
the terminal's chip alone, standing behind; the
words 'files' and 'verse' lay their chips and move
the blue between them; one press on the files
chip raises the files window, its title bar and
its chip both turning blue; six windows opened by
their words stand chipped together, and Escape's
closing packs the chips again with the closed
window's ground restored; the calculator, opened
last over the terminal at their shared first
place, yields to one press on the terminal's
chip; and at large print the chips stand large
with the terminal's on the lower row, the bar's
name and clock whole beside it. The proofs for
Stones 38, 33, 28, 23, 29, 30, and 31 and the
no-witness proof pass with it (Stone 33's pointer
check failed once on this bench — twenty pixels
at the arrow's own resting place, a screendump
caught mid-carry — and passed on the re-run, on
this build and on the baseline alike). Bench-
proved, as every stone here; the witness that
counts is Tyler's own in UTM, still to come.


### Stone 40 — Names in the files window

The files window could list what the disk keeps
and, since Stone 27, let a note go — but a kept
thing could not be given a name, and a note could
not be copied. Both stand now, in plain words on
the window itself. With this stone the files
window's keeping work stands whole — rename,
copy, and delete together, the first line of the
ARM gate's reckoning for Files.

**Names, kept where the things are kept.** A
note's name lives in its own slot's tail — the
bytes after the words' forty-three-letter
measure, which nothing before this stone ever
wrote: the name's length at the slot's
forty-fifth byte, its letters after it, nineteen
letters at most. The picture's name lives in its
header's spare bytes the same way (the length at
the sixth byte, forty-three letters at most).
Nothing already kept moves: a slot or header laid
before this stone reads as carrying no name, and
the thing then stands under what it always stood
under — a note under its own words, the picture
under "A picture you painted". The files list
shows the name where one stands; a picked note's
words still stand at the window's foot, so what a
rename leaves alone is always in sight. A note's
name rides its slot whole through `notesave` and
`notesload`, which have always carried the slot's
sixty-four bytes entire; the picture's name is
kept by the main body in the notes block's
eleventh slot, read back at boot by the new
`picnameload` and handed to every `picsave`, so
a keeping never rubs it out — and a canvas
cleared clear through, which lets the picture's
keeping go, lets its name go with it.

**The naming way.** While a note stands picked,
"Rename" and "Copy" stand at the window's foot
in white, left of Stone 27's "Let this note go"
(which does not move); while the picture stands
picked, "Rename" stands where the letting-go
words stand for a note. A press on one opens the
naming way in the list's place: the thing being
named shown whole — a note under the name it
stands under, with "Its words:" and its words
below, so a rename's leaving-alone stands in
sight; the picture under its name, with the word
that the picture itself will not change — the
keeper types the new name into the window (the
desktop's own typing, resolved under the same
shifts and Caps Lock as the editor's draft, and
stopped at the name's measure, which the window
says plainly), and Enter keeps it. The pick
cannot move while a naming stands, as it cannot
while the letting-go asking stands; Escape puts
the naming away and leaves everything as it was.
Every change the naming makes — opening,
typing, a keeping, a refusal — repaints by
Stones 34 and 35's region road over the files
window alone (`layroadwins` over window 3, then
`paintregion`), as the feather visits already
widen that road to this window when a keeping
changes its list.

**The refusals, in plain words in the window.**
Enter on an empty name is refused: "Write the
new name first." A name that already stands on
the list is refused: "That name already stands.
Pick another name." — the reckoning is over the
name each listed thing stands under (its given
name, or its words, or the picture's plain
words), the thing being renamed excepted, so no
name is ever given twice and nothing is silently
overwritten. A copy asked of a full page is
refused with the page's own words. A refusal
changes nothing: the naming stands open with the
name as typed, and the keeper may type another
or put the naming away.

**A copy is a real second keeping.** Copying
lays the note's whole slot into the page's next
free place under the new name and writes the
page through by the same `notesave`, so the copy
stands on its own sector with the first note's
words whole: letting the first go leaves the
copy whole (proved), and changing either one —
the editor writes a note's words in its own
slot — never touches the other. A rename is
written through the same store paths, so a name
stays across a restart as the things themselves
do (proved).

**One honest limit.** The picture can be renamed
but not copied: the disk's picture store holds
one picture (sectors 80 to 83, one header), and
a copy would need a second picture's place that
does not stand there. The window offers the
picture no "Copy", and this stone does not
invent the store a bigger shape; a multi-picture
store is a stone of its own, for Tyler's word.

**The doorman's claim, raised once more.** This
stone's growth carried the kernel's staged
segment end to **336,715 bytes**, past the BIOS
doorman's 320 KiB claim — the measure Stones 26,
29, and 32 met the same way. The claim stands at
352 KiB now, and the module stages stand above
the whole of it in the last 32 KiB of low ground:
settings at 0x98000 (2 KiB), the feather at
0x98800 (6 KiB), the paint feather at 0x9A000
(8 KiB), and the calculator feather at 0x9C000,
its 16 KiB claim ending at 0xA0000 exactly, where
the firmware's reserved ground begins — as its
claim ended there in Stone 30's first laying.
No stage stands inside another's claim, as
always; the doorman's own map (in
`boot/cardnull-boot.asm`) tells it in full, and
says plainly what this laying leaves: no low
ground above it, so a system that outgrows
352 KiB must find its stages another road. The
EFI doorman, which claims its pages from the
firmware, needed no move.

Proven by `prove-stone40.sh`, in two boots and
sixty-two checks, with the disk's own bytes
checked between the boots: the naming words at
the files window's foot; the naming way opening
on the picked note with its words whole; an
empty name and a name that already stands each
refused in plain words in the window, with
nothing changed, and Escape putting the naming
away; the first note renamed to "garden notes",
standing under its new name with its words whole
at the foot; a copy laid under "garden copy",
standing picked with the first note's words
whole; the first note let go through Stone 27's
asking, and the copy still opening whole after
it; the kept picture renamed to "garden
picture"; and, after a restart, the copy and the
picture standing under their given names, the
copy's words whole in the files window and in
the editor — the stores' bytes between the boots
carrying the copy on its own sector with its
name in its slot's tail, the wiped fourth
sector, the let-go note's name nowhere left
behind, and the picture's name in its header
with the picture's own bytes untouched. The
proofs for Stones 39, 38, 33, 27, 26, 30, 24,
19, 15, 9, 22, 23, 25, 28, 29, 31, and 17 pass
with it, and the disc proof, the no-witness
proof, and the feather-start proof with them.
Two proofs fail one check each on this build
and on the pristine Stone 39 baseline alike —
Stone 20's, that the typed word "eastern" is
answered in plain words, and Stone 21's, that
the word "notes" answers the notes are kept
until the machine is turned off — so they are
not this stone's doing, and they are recorded
here as Stone 39 recorded the faults it found.
Stone 28's proof failed one check once on this
bench and passed on the re-run, on this build
and on the baseline alike — the same family as
Stone 33's known pointer flake. Bench-proved,
as every stone here; the witness that counts is
Tyler's own in UTM, still to come.

### Stone 41 — The Bible reading window, and the doorman set right

The eleventh window is a reading window: the
whole book of Jonah, in the World English
Bible's own words, kept in the system itself
(`src/bibletext.nifla`, a library in the build's
list) and read at length without any disc or
disk beyond the one the system stands on. It
opens on a contents page — "One whole book
stands here: Jonah, in the World English
Bible's own words. Pick a chapter:" — with the
four chapters listed and the picked one standing
white on blue; the arrow keys move the pick,
Enter (or the foot's "Read") opens the chapter,
and the book reads in thirty pages, its words
wrapped at thirty-six letters to the window's
measure. A reading page's foot offers "Back",
names the standing page ("Page 2 of 30"), and
offers "More"; the down and up arrows turn the
pages the same way, the last page's foot offers
"First page" back to the contents, and Escape
closes the window. Four roads lead in, as they
do to every window: the typed word `bible`, a
ninth desktop icon (a blue book with a gold
cross, the palette's gold, ninth down the left
edge), the start menu's ninth choice (the menu
stands ten choices tall now, Rest still last),
and a ninth chip on the bar. The window's
standing lives at the desk's end — its open
mark at 424, the standing page at 428, its
place at 432 and 436, the contents pick at
440 — and the desk stands 444 bytes now. (The
standing begins at 424 and not 420 for a reason
the bench taught while this stone was built:
the terminal's answers-block address at 416 is
read whole, eight bytes at a time, so its high
half at 420 must stand empty; a first laying
that wrote this window's open mark there sent
the address wild and the window would not open.)

**The doorman set right.** This stone's growth
carried the staged file to 484,880 bytes, and
with it an old fault in the BIOS doorman stood
revealed — the hardest hunt in this repository
so far, and its verdict is recorded plainly:
the fault was never in this window's source,
and never in the Nifla compilers, though a
day's bisection first blamed the bare compiler.
What was happening was a reset. The doorman's
header had long carried a claim — 352 KiB at
the last raising — for the system file's stage
at 0x40000, and the file had outgrown the claim:
its stage in truth runs to 0xB6260 and had
swallowed both the module stages at
0x98000–0xA0000 and the protected-mode stack's
top at 0x8F000, which none of the claim's
raisings (Stones 20, 26, 29, 32, 40) had ever
moved. The doorman's own pushes in its
segment-copy loop then landed inside the staged
file and overwrote the system's code, and the
staged settings and feather overwrote the
segment's tail of strings; a pointer press on
the running desktop derailed on the overwritten
code, faulted, and reset the machine — wearing
the look of the Bible window closing, since the
fresh boot's desk differs from the running one
in just the two fields a close writes. Found by
a full-image diff of the running kernel against
its file and an interrupt trace of the press
(November 20, 2026), and fixed the way this
note's map now tells: the stack's top moved to
0x3F000, below the system stage and above the
loader's own data, and the four module stages
moved to the free low ground between that data
and the stage — settings at 0x10000, the
feather at 0x10800, the paint feather at
0x12000, the calculator feather at 0x14000.
On the healed loader a press no longer resets
the machine, and the running kernel stands
byte-identical to its file across the whole
segment but for one bit the CPU itself sets in
the GDT. The EFI doorman never staged the
system on fixed ground — it reads its files
into the firmware's own buffers and lays the
segments straight from them — so this fault was
the BIOS door's alone; its own verification,
owed since this hunt, is the next thing taken
in hand after this stone.

**The build keeps the laying now.** A stage
check stands in build-iso.sh (the OS half of
the armor Nifla's Stone 43 specified): on every
build, by the files' actual sizes and never any
claim, the staged system's span must meet no
module stage and not the stack's top, every
module's stage span must meet neither the
system's span nor another stage, and every
module file must fit its stage — and a build
that breaks the law stops there and says so, in
plain words, instead of a window misbehaving on
someone's screen months later. The check was
itself proved on the bench: a settings file
grown past its stage stops the build with the
law named.

Bench-proved by prove-stone41.sh in two boots
and 109 checks — the contents page decoded line
by line, Jonah 1 read word for word against the
bundled text, the pages turned by the arrows
and by presses on the foot's own words (the
presses that reset the machine before the
doorman was set right), Jonah 4 read to the
book's last page, First page home, Escape
closing; and the icon, the close mark, and the
menu's Bible choice in the second boot — with
the disc proof and the Stones 40, 39, 38, 17,
no-witness, and feather-start proofs passing
together (Stone 17's USB boot failed once on
this bench's emulated USB road, as it has
before, and passed whole on the re-run). Two
aims of the second boot's proof were corrected
where the proof, not the system, had them
wrong: the close mark is pressed at its own
cell's center, (920, 488), and the icon's name
is read where it stands in the clear — its
first letter beside its picture, the terminal
window at the rising covering the rest, as a
window stands over the icons it covers; the
name whole is read on the opened window's own
title bar. Bench-proved, as every stone here;
the witness that counts is Tyler's own in UTM,
still to come. Committed locally only: the
ferry to GitHub is deferred to the batch at
chain end, when Stones 40–44 travel together.


### The feather's card moves onto the feather — Nifla Stone 20, adopted (November 15, 2026)

This is not one of this system's own stones; it is the
language's Stone 20, taken into the system the day it
stood. Until now the welcome feather rode the disc as two
modules — its image, and a separate 32-byte binary card
beside it (the image's length and FNV-1a checksum as
eight-byte numbers), laid by this repo's own
`tools/make-modules.py` and read by the door from the
card module. The compiler now lays a plain-text card at
the feather's head itself (`niflac --bare --guest
--feather`), so the feather rides as ONE module —
`build/welcome.feather`, on the disc as `feather.fea` —
and the door reads the card from the feather it is
handed:

- `build.sh` builds the welcome feather with `--feather`;
  `tools/make-modules.py` shrank to the one thing still
  honestly its own — the settings module — and says so in
  its header. The card half is retired.
- The boot lift finds the feather by the card's first
  line ("CARDNULL FEATHER 1") instead of by a promised
  length; the settings are read as before.
- The door (`src/featherdoor.nifla`) parses the card's
  lines in plain Nifla — `name:` and `needs:` are for
  people and are stepped over; `bytes:` and `checksum:`
  are read and checked — reckons the FNV-1a checksum over
  the program bytes after the card's blank line, and lets
  the feather in only when the card is whole, the program
  is exactly as long as lifted, and the reckoning matches
  the promise. The refusals are the same plain words as
  before: no carded feather on the disc, or "The feather
  on this disc is not whole, so it was not let in."
- Both doormen (the BIOS bootloader and the EFI loader)
  stage and hand over two modules now, and the disc
  carries `feather.fea` in both its trees.
- The adoption also surfaced a latent fault in the BIOS
  doorman's staging, found by the proof regression and
  fixed in the open: the modules staged at 0x60000 and
  0x62000, inside the system file's own 192 KiB staging
  claim at 0x40000, on the old reckoning that the system's
  text ended well below them. The door's growth carried
  the text's tail — and its GDT — across the settings
  stage's line (the GDT at file offset 0x201F0, the
  settings splash at 0x20000–0x20200), and the staged
  settings overwrote the GDT's code descriptor: the
  adopted system died at its first far jump through its
  own doorman, while QEMU's loader (which does not stage
  there) booted it fine. The module stages now stand at
  0x70000 and 0x72000, above the whole claim, and the
  doorman's header says why, so no stage ever sits inside
  another's claim again.

The door's honesty is unchanged: the checksum proves the
bytes match the card and nothing more (it is not a
signature), there is no isolation yet, and a faulting
feather still stops the whole machine. The full proof
regression passes on the adopted build — the fifteen
live proofs (stones 3–9 and 12–18, and prove-iso) —
including the Stone 5 door proof in its new shape: the
feather as laid visits and goes home, and a copy with
one byte flipped in its program is refused in plain
words and never appears.

### Stone 42 — The Shield shows itself

The feather door's guard has stood since Stone 5:
every feather that would visit is checked at the door
before it may — its card is read, its bytes are
reckoned against the card, and only a feather whose
reckoning matches is let in; one that does not reckon
true is turned away in plain words and never runs.
Until this stone the guard worked invisibly. Now it
shows itself, in a twelfth window named Shield.

The word 'shield' opens it, a tenth desktop icon
stands for it (a blue shield with a gold cross, in the
icons' own palette gold), the start menu carries it
as its tenth choice of eleven, and the bar shows its
chip when it stands open, like every window's. The
window itself is one still page in plain words: what
the guard does at the door, and two reckonings the
desk now keeps — how many feathers have been let in
since this rising, and how many turned away. The
reckoning is kept at every receiving of a feather —
the welcome feather at the rising and every visit,
opening or carried-press alike — because the door
re-reckons the card on every visit, and the Shield
counts what the door does. A disc carrying no feather
counts as neither. The desk grew twenty bytes for the
window and its reckonings (places 444 to 463; the
desk stands 464 bytes).

Two truths stand on the page, and they are the
standing design, not settings: the Shield has no
switch — it cannot be turned off, and there is no off
switch anywhere for it — and it sends nothing
anywhere: the reckonings live in the desk's own bytes
and leave the machine never (the system has no
network at all). The guard itself is unchanged by
being seen: same card, same reckoning, same refusal.

Proof: prove-stone42.sh, two boots, 43 checks. The
first boot walks every road in (the word, the icon,
the menu's choice, the bar's chip), reads the page's
twelve lines whole, watches the let-in reckoning rise
when a feather visits, and closes the window by its
mark and by Escape. The second boot carries a
tampered feather — one program byte flipped after its
card — and the Shield's page shows it turned away,
one, with none let in, and no visit standing. The
companions pass: prove-iso, prove-stone38,
prove-stone39, prove-stone40, prove-featherstart,
prove-efi, and prove-nowitness (one check on its EFI
boot flickered once under a throttled bench and passed
whole on the re-run). Stone 41's own proof now fails
its start-menu checks, as Stone 31's did at Stone 41:
the menu grew a choice and stands a row higher, and a
stone's proof speaks for its own stone's world — the
new menu is read whole in this stone's proof instead.
Bench-proved on the QEMU bench; Tyler's own witness
in UTM still stands ahead of it, with the batch.

## The witness fix (November 15, 2026)

The adopted build was delivered to Tyler's Mac and
witnessed in UTM that afternoon, and the witness found
what the bench had not. At the SeaBIOS door: a black
screen until he typed, and then the TEXT face — not the
drawn desktop — with the welcome chime unheard. At the
UEFI door: a black screen that typing could not wake at
all. The founding Stones 1–5 disc, booted in the same
setup that morning, had painted its face at once and
worked throughout. All fifteen live proofs had passed
on the witnessed build — because the proofs drive the
machine with injected keys and read its memory or its
screen afterwards, and a fault in the first paint, or
in the road before it, is invisible to that method.
The proofs' correction stands at the end of this entry;
first, what was wrong.

**The UEFI door was dead before the system was ever
reached — proven, and reproduced on the bench.** The
EFI doorman's last step, the handover
(`boot/cardnull-efi-hand.S`), walks the machine down
out of the firmware's 64-bit world: a far return
through its gate lands it in 32-bit compatibility
reach, where paging is turned off and the system is
entered. That piece ran where the firmware had laid
the doorman's own image, on its header's stated trust
that "the firmware lays its applications in the
machine's low memory, as the bench's firmware does."
A firmware is free to lay the image ABOVE the
four-billion line — and the bench's own firmware does
exactly that on the q35 machine shape (image base
about 0x140000000, the handover's gate table standing
at 0x14003000, read back from the stopped machine). In
compatibility reach an instruction pointer is
thirty-two bits wide: the high half of the handover's
address fell away at the far return, and the processor
walked off into whatever stood at the truncated
address, executing stray bytes in low memory with the
firmware's page tables still standing. The system was
never entered — no face, no chime, no answer to keys:
the witness exactly. On the bench's ordinary machine
shape the same firmware lays the image low, the
truncation is harmless, and the door had always
worked — which is why the bench never saw it.

The fix: the handover now stands as one self-carrying
piece — its code, its gate table, and the gate's
pointer inside one span, every inner address reckoned
from the instruction pointer at the run — and the
doorman copies it whole onto a low page it claims for
the purpose (0x8E000, claimed as loader code) and
calls it there. The walking down now always stands on
low ground of Cardnull's own choosing, wherever the
firmware laid the rest. Two smaller faults at the same
door were fixed beside it: the graphics mode search
stopped one short of the firmware's last mode (the
specification's MaxMode is the last mode's own number,
not the count), so a firmware whose only matching
picture stands last would have been refused a picture
that was there; and a failure after the doorman has
set its own picture now gives the firmware its own
picture back before saying its words, because the
firmware's text console keeps drawing in the mode that
stood when the doorman arrived — words said into the
doorman's mode could land on a screen nobody is shown.

**The BIOS door: the grant walk was hardened where it
was genuinely weak.** The bench could not make this
door refuse on any firmware it has: SeaBIOS on both
machine shapes and VMware's picture firmware grant
the asked-for mode with the walk as it stood, and the
one firmware that refuses (the Cirrus one) honestly
offers no 1024x768x32 mode at all — measured mode by
mode with a diagnostic doorman that recorded its own
decisions — so the text fallback there is correct, and
still stands. But the walk carried real hazards of
exactly the witnessed shape, and they are fixed:
both VESA information blocks are wiped before each
asking (the grant was once read out of a block never
cleared, so a mode's framebuffer address or pitch
could be inherited from the mode asked before it);
the controller is asked with the "VBE2" mark standing
in its block, the standard's own way of asking for the
full answer; the asked depth is read from the system's
header instead of assumed; a mode whose block carries
no framebuffer address is refused as no grant and the
walk goes on; the pitch falls back to the block's
linear scan-line field, then to the shape's own
reckoning, when the plain field stands at nothing; a
set is believed only when the firmware, asked which
mode now stands, names the chosen one; and the walk
is bounded, so a broken mode list cannot hang the
door. The system itself now refuses a hollow grant
too: a picture whose address is nothing at all no
longer raises the face of light.

Two parts of the witness the bench could not find in
the machine, and they are recorded as such. The text
face's wait for a keypress: on every firmware the
bench has, the machine paints its face — either face —
before any key is pressed (the new proof below watches
it happen with empty hands), and the kernel's road to
the first paint holds no wait a key could release;
the wait lives in how the emulator's window presented
the frame, not in what the machine drew. The welcome
panel's clipped lines: the panel's drawing — its
place, its size, its very words — is the founding
build's own, unchanged since the morning disc that
showed them whole; the clipping is of a piece with
the wait, a matter of the presented frame, not of the
drawing. And the chime's silence at the BIOS door
stands under Stone 18's own caveat: an emulator may
simply not route the personal computer's speaker. (At
the UEFI door the silence needs no caveat: the
machine never rose, so nothing could sound.)

**The proofs changed, so this class cannot hide
again.** `prove-nowitness.sh` joins the standing set:
five boots of the shipped images — the disc at the
BIOS door on both machine shapes, the disc at the EFI
door on both, and the stick — sending NO key and NO
mouse movement at all, only watching the screen until
the drawn desktop stands on it. Before the fix, its
fourth boot (the EFI door on q35) stayed pure black,
the witness reproduced; now all five paint. The full
regression stands on the fixed build: the fifteen
live proofs pass, and the new no-input proof with
them.

## The feather paint fix (November 16, 2026)

The same afternoon's witness carried a second fault,
in the feather's visit on the face of light: the
feather window opened and the visit stood, but its
writing was garbled — letters dropped in a steady
rhythm and the green panel banded — while every word
the system drew itself on the same screen stood
clean, and the door's own line below the window
("The feather visited, and has gone home again.")
read whole. Tyler read "A fetheris vsitig" for
"A feather is visiting" and "I wa cheked irst
andI amwhol" for "I was checked first, and I am
whole."

**The fault was in the showing, not the visit —
proven, and reproduced on the bench letter for
letter.** On the face of light a feather paints a
block of text cells in the host's keeping, and the
host shows those cells as light (Stone 9). The
showing (onefeather, in the main body) laid each
cell at the place the layout reckonings give its
text-face row and column: laycol squeezes the text
face's eighty columns onto this face's sixty-four,
so every fifth pair of neighboring cells landed on
the SAME face cell and the later painting overwrote
the earlier — the letters at the squeezed places
simply never stood (the 'a' of "feather", the 's'
of "was", the 'f' of "first"); layrow stretches
twenty-five rows over forty-eight, so the panel's
rows landed two face rows apart with the window's
black ground showing between them — the green
bands. Decoded from a bench screendump with the
system's own letter shapes, the pre-fix painting
reads exactly as Tyler read it, and the reckoning
alone, run on paper, gives the same three garbled
lines. The system's own words were never garbled:
they are drawn in the face's own grid to begin
with, and only this one showing ever scaled. The
text face was never garbled either: there the
feather paints the screen's own memory one cell
for one cell.

The fix: the feather's cells are now CARRIED, not
scaled — each stands in the face's own grid exactly
one cell from its neighbor, the panel's first cell
at the feather window's second column and third
row, counted on one for one from there. The window
itself is sized to hold them: fifty-four cells
wide, centered, nine high, its place reckoned once
(fwleft, fwtop, fwwide, fwhigh in the main body)
and taken from that one reckoning by both the
painter and the pointer's pressing, so the two can
never disagree about where the window stands.

**The proofs changed, so this class cannot hide
again.** The standing pixel proofs counted green
and white in bands — and garbled letters carry the
same colors as whole ones, which is why this
shipped. `prove-featherpaint.sh` joins the standing
set: it boots the shipped disc, receives the
feather, and DECODES the painted window against the
system's own letter shapes — the feather's three
lines must read exactly as written, the panel must
stand solid with no unpainted band, and the
system's line below must read whole. On the pre-fix
build it fails five checks; on the fixed build it
passes, and the full standing regression passes
with it (the founding Stones 1 and 2 proofs, which
describe the pre-face screen, fail on the fixed
build exactly as they failed before it — their
staleness, unchanged).

## The pointer trail fix (November 16, 2026)

The same witness carried a third fault: dragging the
pointer across the pixel desktop left DOTTED PIXEL
TRAILS — pixels under the pointer's path were not
restored, and dotted remnants stood on the desktop
where the arrow had passed. Kernel-drawn static
screens were clean; the corruption appeared only
after pointer MOVEMENT, which is why the bench
proofs, which had never compared the desktop after
movement, let it ship.

**The fault was in the save's measure, proven and
reproduced on the bench.** The pointer keeps the
patch of screen under its arrow in a save block and
lays it back when the arrow moves on (Stone 13).
The arrow's black shape stands fourteen rows tall
at y + 2 to y + 15 within its patch, and its white
edge is laid one pixel around the shape — so the
edge's bottom pass paints the shape's last row
again at y + 16, one row BELOW the sixteen-by-
sixteen square the save kept. That row was drawn
but never saved and never laid back: every place
the arrow had stood kept exactly the five white
pixels of its last row (at x + 2, x + 3, x + 4,
x + 8, x + 9). Reproduced on the bench before the
fix: after the arrow moved away, the sixteen kept
rows stood whole — not one stray pixel — and those
five pixels at y + 16 stood white on the black
ground, at the first stop and at every stop after.
The restore's timing and place were always right;
the save was simply one row too short for the
arrow it kept.

The fix: the save and the laying back now cover
the arrow's whole footprint — sixteen pixels wide
and SEVENTEEN tall — the save block is grown to
hold it (16 × 17 × 4 = 1088 bytes), and the
pointer's place is kept seventeen rows from the
screen's bottom edge, so the whole patch always
stands on the screen. The arrow itself is drawn
exactly as before, its point at the same place.

**The proofs changed, so this class cannot hide
again.** Stone 13's proof moved the arrow and
checked the square it left — sixteen rows of it —
and passed, because the trail stands in the
seventeenth row it never looked at.
`prove-pointertrail.sh` joins the standing set: it
boots the shipped disc, takes a reference picture
of the desktop, drags the pointer through wide
moves and a small-step drag across different
grounds and home again, and requires the desktop
afterwards to agree with the reference at EVERY
pixel below the top bar (whose clock honestly
advances), with the old trail row at every stop
named and checked on its own. On the pre-fix build
it fails with 55 differing pixels — 25 of them the
five-pixel remnants at the five wide stops, the
rest along the drag's stands; on the fixed build
the two pictures agree at every pixel, and the
full standing regression passes with it (the
founding Stones 1 and 2 proofs fail on the fixed
build exactly as they failed before it — their
staleness, unchanged).

## The feather start fix (November 16, 2026)

Booting the delivered disc of that day, Tyler
witnessed a plainer fault, in his own words:
"feather still say feath by the way when the
operating system starts." When the operating
system starts, the feather window's title read
"Feath" — the word "Feather" losing its last two
letters, "er", in the first view a person meets:
at the desktop's rising both windows stand open,
the feather's behind the welcome's, its title bar
in plain sight before any word is typed.

**This is a different defect from the feather
paint fix above, and the bench proved it so.** The
paint fix was in the showing of the feather's own
cells — cells scaled from the text grid onto the
face of light, letters overwritten inside the
visit's panel. This fault is in the system's own
chrome, in a different routine entirely: a window's
title is drawn by naming a span — where the text
begins and how many letters of it stand — and the
feather window's painter (`onefeather`, in the
main body) named a span of **five** letters for
"Feather", the Files window's measure, where
"Welcome" names seven, "Settings" eight, and
"Paint" five for its five. `pixtext` draws exactly
the span it is named, no more: five letters stood,
and the last two were never drawn at all — not
clipped by the window's edge (the window is
fifty-four cells wide, the title seven), not
overwritten by a later painting, and not scaled.
Every other place the word stands at startup was
read on the same boot and stood whole: the
window's own body ("No feather has visited yet.")
and the invitation's "feather" are drawn by
`pixline`, which names its span from the text's
own length, and they never lost a letter. An audit
of every title span in the main body found this
one alone short of its word.

Reproduced on the bench before the fix, from the
startup path exactly as a person meets it: the
shipped disc booted with **no input at all**, and
the startup pixels decoded against the system's
own letter shapes read the title as `'Feath  '` —
five letters and two blank cells — while the body
and the invitation read whole on the same screen.

The fix is the span itself: `onefeather` now names
all seven letters of "Feather", with the reason
written beside it in the source. Nothing else
changed — no geometry, no paint order, no other
window's title.

**The proofs changed, so this class cannot hide
again.** The feather-paint proof types `feather`
first and decodes the visit; the no-input witness
proof watches the startup face but counts colors
in bands, and five whole letters carry the same
colors as seven. `prove-featherstart.sh` joins the
standing set: it boots the shipped disc, sends no
key and moves no mouse, and DECODES every place
the word "feather" stands in the startup view —
the feather window's title, its body's sentence
before any visit, and the word in the invitation
line. On the pre-fix build (a pristine worktree of
Stone 25) it fails one check, reading `'Feath  '`;
on the fixed build it passes all four, and the
neighboring proofs pass with it — the feather-paint
proof (8 of 8), the no-input witness proof (five
boots), the ISO proof, and Stones 14, 23, and 24.

### Stone 43 — The USB stick in the running system

Until this stone a USB stick could only be a door:
the system booted from one (Stone 17) and never spoke
to it again. Now a mass-storage stick standing on the
xHCI bus is raised by the running system itself, and
its sectors are read and written while the system
runs — a new library, usbstick.nifla, carrying a
bulk-only-transport driver on the controller the
keyboard road set walking, with the SCSI words the
carriage speaks (test-unit-ready, read-capacity,
read, write, synchronize-cache), one sector at a
time.

The stick can carry the keeping. Its library holds a
twin of the keeping's whole layout — the settings
card at sector 8, the notes page at sectors 64 and
after, the kept picture at sectors 80 and after, in
diskkeep.nifla's very shapes — and the choice of
which disk keeps is made once, at the rising: a
fitted hard disk keeps its place, as it always has,
and the stick keeps when no hard disk stands fitted.
Every keeping call in the main body goes through a
row of wrappers that hand the call to the rising's
keeping disk, so no call site knows which disk it
speaks to. The word 'usb' reports the stick beside
the keyboards ("A USB stick is here. It holds 16384
sectors." for the bench's stick), and when the stick
is the disk offered, the rising's offer names it:
"A USB stick is here. Type setup to let it remember
your choices." Behind the setup gate's yes the stick
is carded and cleared exactly as a hard disk is, and
notes and the picture live on it across reboots.

The stone exposed three faults that were already in
the house, and fixed them where they stood; each is
told in its code where it lives.

First, a second device on the xHCI bus broke the
first road's waking. The control ring is shared by
every waking, and the controller reads ahead on a
ring while the reckoning bit matches — so a former
device's leavings, still wearing the first cycle,
were carried out as the new device's own askings,
and the new device's true askings, laid behind the
reading, were never heard. With a stick woken before
the keyboard, the keyboard's waking was answered by
the stick's leftover askings and the keyboard never
woke; a lone device was never harmed, its ring being
clean from the making. The addressing now scrubs the
ring clean and stands the laying hand at its head
before each device is addressed on it (xlayaddress,
and the stick road's ulayaddress alike), so a fresh
chain always meets a dead reckoning after it.

Second, a device the keyboard walk woke to ask its
kind and set aside stood still addressed, and
refused a second addressing outright — the keeping
road's raising of the stick failed at its address
command for exactly that reason. The walk now sets
down every device it does not keep (the Disable Slot
command), giving its claim back, and the keeping
road does the same for a candidate it cannot keep.

Third, the keeping road's waits scan the shared
event ring, and a keyboard completion met there was
passed by — and the poll re-arms the keyboard's
interrupt door only when it sees that completion
itself, so one passed by left the keyboard silent
for good: after the setup gate (whose sixty-six
writings to the stick scan the ring many times) no
word typed was ever answered. A waiter that meets
the keyboard's completion now keeps the keyboard's
service on its behalf — the keys read into the
queue, the door armed again — exactly as the poll
would (xkbkeep, called from the command wait and
the stick's transfer wait).

And the stone outgrew the doorman's stage. The
system's segment, staged at 0x40000, crossed
0xA0000 — where the firmware's reserved ground
begins — and its tail bytes were lost into that
ground: the desktop wore the loss as small
wrongnesses (an icon's name read blank, a feather's
visit failing) while every direct-loaded proof stood
green, the loss living only in the doorman's road.
The stage could not be raised, the firmware's disc
service addressing no higher than its first
megabyte, so it came down the hill to 0x20000, the
segment ending at 0x839D7 with the reserved ground
untouched above it, and the protected-mode stack
tucked from 0x3F000 into the free ground at 0x1F000
between the module stages and the stage. The build
check (build-iso.sh) now measures the segment's own
end from the file's program headers and holds it
below 0xA0000, loudly. The doorman's own note tells
the whole laying, as it always has.

Proof: prove-stone43.sh, four boots, 36 checks. A
blank stick and no hard disk: the stick is offered,
'usb' reports it, the keyboard on the same bus
stands ready, the gate's yes gives the stick the
keeping, and two notes are kept on it — the stick
image's own bytes then prove the card and the notes
stand on the stick, in the disk's layout. The same
stick booted again: the notes are read back, a third
is kept, and the bytes prove the page grew. No
stick: nothing is offered and 'usb' names none. A
blank stick and a blank hard disk together: the hard
disk keeps its place, is offered and carded, and the
stick's image stands byte-identical after, never
written. The companions pass: prove-iso,
prove-stone6, prove-stone8, prove-stone15,
prove-stone32, prove-stone38, prove-stone39,
prove-stone40, prove-stone42, prove-efi,
prove-nowitness, and prove-featherstart;
prove-stone41 fails only the two start-menu checks
that went stale at Stone 42, as it did there.
prove-stone17 (the USB-disc boot) fails on this
bench today on the Stone 42 tree as on this one —
its emulated USB boot has always been intermittent
here — and no real stick has booted the system yet:
that witness, like every witness, is Tyler's in UTM
and on his own hardware.

### Stone 44 — A second screen

A machine may carry more than one display adapter,
and until this stone the system never looked: the
doorman grants one screen, and one screen is all it
ever raised. Now, at the rising, the running system
walks the PCI bus for a second display adapter and,
when one stands, raises a still companion page on
it — a new library, twoscreen.nifla. The page is
not a second desktop and not a mirror: no window
stands on it and nothing moves there but the
clock's minute. On the desktop's own deep glass
ground, in its pale ink and the system's own
letters, it carries the name Cardnull, the words
"The second screen", the day and the date in plain
words, the clock's face, and the Psalm 127 lines —
"Unless Yahweh builds the house, they labor in vain
who build it." The main loop paints it again when
the minute turns, beside the bar's own drawing. The
rising's answers name it in plain words — "A second
screen is here." — and when no second adapter
stands, nothing anywhere changes: the raising
answers no, and the page is never painted.

Three findings of the bench are written into the
raising, each learned by watching the machine
refuse a simpler shape. First, the second adapter
commonly stands under the PCI class "display,
other", not "VGA" — the firmware gives the VGA name
to the first adapter alone — so the scan takes any
display-class device whose framebuffer is not the
granted one, and lets the adapter's own extension
ID word be the true test of the candidate. Second,
the raising speaks the Bochs video extension
through the adapter's MMIO ground (its second
memory region, the registers laid flat at 0x500):
the screen put down, the shape laid — 1024 by 768
at 32 bits, the granted screen's own measure — and
the screen raised with its framebuffer standing.
Third, the extension's mode alone raises no
picture: the second adapter's VGA heart stands in
text mode from its waking, no firmware ever having
set it, and its display path goes on following the
text registers until the attribute register's
graphics bit is flipped through the register window
in the same MMIO ground (at 0x400) — the bench
proved this by contrast, the granted adapter
following an extension mode-set at once while the
second head stood at its power-on size until the
bit was set. Every word the raising sets is read
back before the standing is claimed: a screen that
did not take its mode, or its graphics bit, is no
screen, and the raising answers honestly.

The bench proof (prove-stone44.sh, sixteen checks)
boots the shipped disc twice. With a second adapter
fitted (the bench's secondary VGA) and the clock
pinned to a known morning: the main desktop stands
untouched, and the second head — read through the
monitor's screendump for that device, by a helper
this stone adds to tools/pixels.py — stands at
1024 by 768 on the glass ground, every line of the
page decoded against the system's own letter
shapes, the clock's face among them; and when the
minute turns the page stands painted again with a
new minute. With no second adapter: the desktop
stands exactly as before, and there is no second
head to read. The companions pass: prove-iso,
prove-stone38, prove-stone39, prove-stone40,
prove-stone42, prove-stone43, prove-efi,
prove-nowitness, and prove-featherstart (three of
them — the Shield's, the EFI door's, and
nowitness — failed first-frame reads in the first
loaded batch and passed whole on a quiet re-run,
the bench's known timing flake); prove-stone41
fails only the two start-menu checks that went
stale at Stone 42, as it has since that stone. All
of this is bench-proved only: no real machine's
second monitor has carried the page yet, and that
witness, like every witness, is Tyler's in UTM and
on his own hardware.

### Stone 45 — The repaint roads healed

Tyler witnessed the Stone 44 build in UTM the day
it landed (November 24, 2026) and found two faults
with his own eyes: dragging the welcome window left
its body a big flat gray, with garbled streak lines
along the rows where its words should stand, and
while a window moved, all the windows flickered.
The bench's diagnosis (kept with the day's scratch)
pinned both to the repaint roads, and this stone
heals them there.

The face paints straight onto the screen — there is
no back buffer and no clipping anywhere in it — and
every window's painter first lays its frame's full
undercoat, a flat dark gray (85, 85, 85), and only
then paints the body over it: the welcome's own
body is light (170, 170, 170) with black words. A
region repaint (paintregion, the road Stones 34 and
35 laid) washed its road, re-laid every icon the
road touched — whole, all three rows and the name
beside the picture — and repainted the windows
whose places touched the road. But a pass writes
farther than its road: an icon's whole span can
stand partly outside the road, over a window that
does not touch the road at all; and a repainted
window is painted whole, frame and body and the
shadow's reach past its right and foot, over
whatever stands there — including a window in front
of it whose own place never touched the road. Such
a window kept the writing standing on it with no
body over it: the frame's gray undercoat where its
words belonged, an icon's name stamped across its
body — state right, glass wrong, healed only when
some later whole repaint happened by. The set is
now closed before anything is washed (the
body-always-lands closure): a window whose place
meets a re-laid icon's whole span, or the
place-and-shadow of a window already in the set,
joins the set, and the closing repeats until no
window is added, since a joined window's own
painting writes just as far. Every window a pass
writes on is repainted in that same pass, after the
icons, in the standing order.

The flicker was the drag road itself: at Stone 34
a drag step repainted, whole, every window touching
the union of the ground left and the ground taken —
so as a window crossed the desktop, its bystanders
were washed and redrawn at every step. A step now
paints only what the step itself disturbs
(dragstep): the ground the window is leaving is
washed bare and its icons laid again, and the
window — forward since the hold was taken — is
painted at its new place. The windows a step
uncovers stand washed for the drag's length; the
drag's following gathers the whole road the window
travelled, place by place, and letting the button
go lays one region repaint over that whole road,
which makes the glass whole again, once. The step's
errand travels in the desk at 464 to 475 (the desk
stands 476 bytes now), the way the region repaint's
road travels at 384 — the call's three blocks fill
the machine's registers already.

The stone also restores the drag's own proof.
prove-stone34 had stood broken since the compiler
changed under it: it read the runtime's loop-pass
counter from a global cell, __guard_passes, that
the compiler no longer lays in the kernel (each
loop's guard stands in the loop's own frame now),
so it died before booting and the drag road had no
working guard. The restored proof checks directly
what the counter stood for, and more strongly: the
populated desktop below the dragged welcome window
is hashed after EVERY step of its drag, button
still held, and must stand pixel for pixel
untouched at every instant; and after the drop the
dragged window's own wholeness is proved — a census
of its body's interior finds no frame-gray standing
in it, and all five of its lines decode. Its drags
are taken the way this bench demands: the pointer
paced in small steps, each take-hold confirmed by
the pressed window's title bar turning the front
window's blue before any step is sent, and frames
left to settle between inputs — the bench's mouse
loses packets under repaint load, and a press it
lost is simply tried again. A screendump in the
restored harness is read only after a breath and
believed only when its measure is whole: the first
restored runs read frames a step behind the glass
under this bench's load, took repaints still in
flight for settled desktops, and sent drag steps
into them to be lost. The proof passed whole on
this stone's code — twenty-one checks, the
crossings and the returns of its second drag among
them.

The companion proofs stand: the disc's own
(prove-iso, fourteen checks), Stones 38, 39, 40,
43, and 44, the EFI door, and the feather start all
pass on this stone's tree. Stone 41's proof fails
its two start-menu checks and Stone 42's fails its
eight — the stale-menu reckoning Stone 42's growth
left in Stone 41's proof, met again: those proofs
read the menu at the rows Stone 41's menu stood on,
and Stone 46's growth (the next stone) moves the
reckoning again and mends both proofs there, as
recorded with that stone. The no-witness proof
failed its welcome-panel checks on a single first
frame read mid-paint — its letter checks passed in
the same frame — the first-frame timing flake this
bench has always had; nothing at the rising changed
at this stone.

The bench limit, stated plainly, because it was
measured and not guessed: after the proof's whole
pass, this bench's emulated mouse would no longer
carry a drag at all — a take-hold confirmed by the
title bar's blue, six paced steps sent, and the
window unmoved — and the same harness on the
unmodified Stone 44 tree showed the same standstill,
so the limit is the bench's, not this stone's
roads. Tyler's UTM drags windows on the living
machine (it was a moving drag that showed him the
faults), where the mouse is hardware-paced and
faithful. So the healing stands proved on the roads
and their ordering and on the one whole pass the
bench gave; the witness that the flicker and the
gray body are gone from the living machine is
Tyler's in UTM, still to come.

Addendum (later the same day, on the Stone 46
tree, the bench quiet): the no-witness proof
passes whole — forty checks — and with it the
full companion sweep of the stone before (the
disc's own proof and Stones 38, 39, 40, 43, and
44, the EFI door, and the feather start) passes
on the final tree. The reading above stands
confirmed: the no-witness failures at this stone
were the first-frame timing flake, nothing at the
rising.

### Stone 46 — All the programs in the start menu

At the same witness Tyler gave the word: all the
programs belong in the start menu. The menu named
eleven choices, and two of the desktop's programs
were missing from it — Paint and Terminal could be
opened from their icons or their typed words, but
not from the menu. The menu names thirteen now, and
its choices stand in the desktop icons' own order:
Welcome and Feather first, as they have always
stood, then Files, Editor, Paint, Calculator,
Verse, Help, Settings, Terminal, Bible, and Shield,
with Rest last, as it has always stood. Paint
stands fifth, after Editor, and Terminal tenth,
after Settings — where each stands among its
neighbors on the desktop itself. The menu's
reckoning grew with it: thirteen rows, its foot
still on the bar's top edge, its top two rows
higher; the painter and the pointer read the one
reckoning, as the menu's discipline has always
required, and the two new choices open their
windows exactly as their typed words do — Paint
with its feather's opening visit standing in it,
Terminal brought forward — and the moved choices,
Bible eleventh among them, land where they always
landed.

The stone's proof (prove-stone46) opens the menu,
decodes all thirteen choices at their rows, and
presses the new and the moved: Paint, Terminal,
Bible on its contents page, and Rest, whose panel
Stay then puts away — twenty-two checks, passing
whole. Its presses are taken the way this bench
demands, and the taking is recorded in the proof
itself: the road to each press point is walked in
small steps, a lost press is simply taken again,
and Rest's row — the menu's lowest, eight pixels
from the bar — is pressed first among the choices,
while the pointer's reckoning is freshest; on this
bench the reckoning drifts a little with every move
it is given, and the proof's first runs, which
pressed Rest last, watched that drift spend itself
on the lowest row.

The growth stales the menu reckonings two older
proofs carry, and both are mended here, as the
discipline requires — no check weakened, the same
words decoded at their true rows: Stone 41's proof
reads the thirteen choices from row 33, Bible on
row 43, its press on the Bible choice at that row;
Stone 42's proof the same thirteen, Shield standing
twelfth — on row 44, the very row it stood on
before, the menu having risen as far as the choice
moved down. Both proofs pass whole again on this
stone's tree (Stone 41's, one hundred twelve
checks; Stone 42's, forty-five). The companions of
the stone before stand as recorded there.

### Stone 47 — The drag heal

Tyler witnessed Stones 45 and 46 in UTM that same
evening: the start menu had grown as Stone 46
promised, but windows still glitched when clicked
and moved — the whole window GUI breaking until
the machine was reset — and Paint flickered as it
was painted in. The second bench diagnosis (kept
with the work, DIAGNOSIS2.md) found why Stone 45's
healing had not held: the damage of a drag
accumulates and never heals, because four roads
write outside the reckoning Stone 45 closed. The
terminal's painter keeps its answers and typing
rows at the place the window first stood, so a
dragged terminal spills its answers below its own
foot forever. The desktop's ground texts — the
invitation lines, and the feather-visit receipt
the pixel face stamped on the ground — have no
repaint owner at all, so a wash leaves them rubbed
out for the rest of the sitting. An icon's label
is painted on whatever paper the last pass left
standing, so labels flip black to blue with the
desktop's repaint history. And every press carried
inside Paint or the Calculator was answered with a
whole road wash and region repaint — the flicker
itself, repainting bystanders to answer a stroke.

This stone heals the four roads, in six parts. The
window mover's terminal branch now lays the
console's rows from the window's new top, reckoned
the way the rising lays them, so the answers and
the typing follow their window. A drag's drop pays
one whole repaint of every window instead of the
road-limited region pass, so whatever a drag's
steps left standing is made whole at the drop; the
per-step diet Stone 45 built is untouched, so no
flicker returns during the drag itself. The ground
gains an owner: the invitation's two lines are laid
by one helper the rising and every repaint share,
the whole-face repaint lays them before the icons,
and a region pass reckons before its wash whether
its road touches a line — a touched line joins the
pass's closure like an icon's span, and is laid
again on the washed ground before the windows
whose bodies must land over it. The feather-visit
receipt leaves the ground and is kept where every
other answer is kept, in the terminal's own
keeping. An icon now sets its own paper before it
paints its label's name, so a label's ground no
longer depends on what was painted before it. And
a press visit inside Paint or the Calculator
repaints that window directly — no road wash, no
bystander repainted — while the Files list a
stroke owes (a picture newly kept) is paid once,
when the button is let go, instead of at every
packet of the stroke.

The stone's proof (prove-stone47) stands in five
boots: a terminal-drag census, the labels' paper,
the ground's invitation, the press band, and the
Files owing. What the bench could carry, it
carried whole. The labels keep their paper
(six of seven checks; the seventh is the drag
itself). The invitation stands whole at the rising
and after a crossing region road laid the lines
its road touched (boot 3). A held Paint stroke
writes nothing outside its own window at any of
five steps, its title standing throughout, and the
band around the desktop stands unchanged after it;
the Calculator's press likewise writes nothing
outside its window (boot 4, eighteen of twenty —
the two it could not show are the sum's own line
and a title read taken while this slow bench was
still repainting). The feather-visit receipt is
read where it is now kept, in the terminal, by the
mended prove-featherpaint, which passes whole, and
prove-stone5 passes as it stood — the text face
keeps its receipt at its own row, as it always
did. The companions stand whole at their recorded
counts: the disc (14), Stone 38 (19), Stone 39
(77), Stone 40 (64), Stone 41 (112), Stone 42 (45),
Stone 43 (36), Stone 44 (16), Stone 46 (22), the
no-witness proof (40), and the feather's start
(4). The EFI door's proof read one icon's name
empty on its first run and passed whole on its
second (8) — the first-frame timing this bench is
known for, both runs recorded.

What the bench could not carry is the drags
themselves, and it is recorded plainly, as Stone
45's limit was. On the day of this stone the
bench's emulated mouse would not carry a held drag
on any tree: the diagnosis's own drag sequence,
run on the unmodified Stone 46 tree, ends in the
same blackened, garbled frame it ends in here, and
prove-stone34 — the house's own drag proof — fails
its drags the same way on this tree (ten checks,
every one of them drag carriage or a reading
downstream of a drag that never landed; the
crossed terminal still decodes whole when Tab
brings it forward again).
So the terminal-drag census (boot 1) and the Files
owing's payment at the stroke's end (boot 5) stand
unproven on this bench: their drags never landed,
and boot 5's mid-stroke check, passing, is vacuous
without them — no picture was ever painted for the
list to owe. The roads themselves are as the
diagnosis scoped them and the source shows them;
whether the drag is healed is not the bench's to
say. Tyler's witness in UTM decides, as it decided
for the stone before.

### Stone 48 — The Picture Window

The kept picture — the one Paint keeps to the
disk, standing in the Files window's list since
Stone 26 — could be opened only back inside Paint
itself, at the paint window's own measure. This
stone gives it a window of its own, the desktop's
thirteenth, where it stands open big: every cell
of the kept canvas sixteen pixels wide and
thirty-two tall, the whole canvas 768 by 224
pixels, drawn cell by cell from the picture
block's own keeping — the real kept data, read
through the block's address laid in the desk —
never a placeholder. Its place is reckoned the
way every window's is: fifty cells wide when the
grid leaves room, two short of the grid's whole
width at the large print, sixteen high, first
standing centered at the face's middle height;
painter and pointer read the same place cells, at
both word sizes, as every window's do. The desk
grew for it, 476 to 492: its standing at 476, the
kept picture block's address at 480, its place at
484 and 488, all entered in the desk ledger in
pixface.nifla in the established style. The
forward reckoning grew honestly with it — 13 is
the picture window — through the whole-face
repaint's passes, the region road's closure, the
window mover (which knows its place pair, so the
title bar drags it by Stone 47's healed roads, no
drag arithmetic changed), the Tab cycle, the
Escape closing, the close mark, and the bar's
chips, where it stands eleventh in the icons'
order. No state reckoning changed beyond the new
window's own standing; Stone 47's six parts and
the Shield's truths stand untouched.

It opens three ways. In the Files window, while
the picture stands picked, the foot carries a new
word, "Look at it", beside "Rename", and the
foot's line now names both doors plainly: "Enter
opens it in Paint. Look at it sees it big." Stone
26's own door stands exactly as it stood — a
press on the picture's row, or Enter while it is
picked, opens it in Paint, and Stone 26's proofs
stand on that — so the new window's Files door is
the foot word, the house's own pattern for a
second way into a picked thing ("Let this note
go", "Rename", "Copy" are its kin). The typed
word 'picture' opens it too, and the start menu
gained its choice in the icons' order discipline
of Stone 46: fourteen choices now, Picture
thirteenth after Shield and Rest last, the menu
risen one row higher to stand them (its top row
is 32 now). Chosen with no picture kept, the
window still opens, and its body says so plainly:
"No picture stands kept yet. Paint one in the
paint window and keep it, and it will stand here,
big, to look at." It has no desktop icon, and the
reason is plain: the icon column already stands
full — on the short grid of the large print a
eleventh icon's box would reach past the bar, the
tenth already reaching the bar's top row. Its
doors are the Files word, the menu, the typed
word, and its chip.

One fault of this stone's own making is recorded
because the bench found it: the painter's first
cell reader took the block's address from the
desk as a whole eight-byte word, whose upper half
is the window's own left place standing in the
next cell — a wild address, from which the cells
read as whatever lay there, and the window would
not stand. The desk's cells are four-byte words
and are written so; the reader now reads its
address as one, and the picture stands exact.
(The paint window's older reader of the same
shape stands as it always stood: the cell after
its address has only ever held nothing, and its
readings have been true on every stone.)

The stone's proof (prove-stone48) stands in three
boots. Boot 1 keeps a picture the bench's way —
Paint draws a Red cell and a Blue cell, as Stone
26's proof draws them — and the Files window
lists it; the down arrow picks it, the foot's new
word and its line decode, a press on "Look at it"
opens the picture window forward, and the picture
stands in it in its big measure: the Red cell's
block whole to its corner, the Blue cell's block,
an untouched cell on the canvas ground (17 checks,
whole). Boot 2, with no disk fitted, opens the
window by its word and decodes the empty window's
three plain lines exactly; the menu's fourteen
choices all decode, Picture thirteenth and Rest
last; a press on the Picture choice opens the
window; and with the Files window forward, a press
on the picture window's chip raises it, its bar
blue again (26 checks, whole). Boot 3 boots again
on boot 1's disk, and the word 'picture' shows the
kept picture from the disk's keeping alone — the
Red and Blue cells standing in the window with no
painting done this sitting — and a press on the
close mark at the window's standing place closes
it (5 of 6 checks). The sixth is the drag: the
window was to be dragged three cells right and
two rows up and its picture read whole at the new
place, and the bench's emulated mouse would not
carry the held drag, exactly as Stones 45 and 47
recorded of this bench — the window stood at its
first place through every taking. Its place pair
stands in the window mover as the source shows;
whether the drag carries it is not the bench's to
say, and Tyler's witness in UTM decides, as it
decided for the stones before.

The companions stand whole at their counts: the
disc (14), the EFI door (8), Stone 26 (27), Stone
38 (19), Stone 39 (77), Stone 40 (64), Stone 41
(113), Stone 42 (46), Stone 43 (36), Stone 44
(16), Stone 46 (23), the no-witness proof (40),
the feather's start (4), and the feather's paint
(9). Four companion proofs were mended where this
stone's intended changes staled them, no check
weakened: Stone 26's second boot reads the foot's
new line in the old line's place; Stone 41's
second boot, Stone 42's first, and Stone 46's
first read the menu as it now stands — fourteen
choices from row 32, each loop gaining the new
choice's own decode, which is why Stone 41, 42,
and 46 each count one more check than the stone
before recorded. Stone 34 and Stone 47 fail on
this tree only where they fail on any tree this
bench is given: Stone 34's drags (7 of 19 — every
failure a drag's carriage or a reading downstream
of a drag that never landed, the family Stone 47
recorded), and Stone 47's boots as its own record
leaves them — the labels keep their paper (6 of
7, the seventh the drag itself), the press band
stands at eighteen of twenty with the same two
readings its own stone recorded, and the
drag-census and Files-owing boots unproven as
they stood. Stone 47's third boot was run also on
the unmodified Stone 47 tree as a control, and
the two runs agree check for check, its two
failures the drag and a word typed into the
drag's garbled aftermath; the invitation itself
stands whole in both. Bench proof is bench proof:
nothing here is claimed as witnessed.

### Mend found by Stone 49 — Carried presses reach Paint only when Paint stands forward

Stone 49 was built and, before it was committed,
verified — and the verification found its picture
exchange corrupted: by exactly one byte in the
copying to the stick, and whole in the bringing
in, where the brought-in picture was overwritten
after it landed. Instrumented proof cleared the
exchange itself — its copies are faithful to the
picture block at their moments — and found the
fault in a road Stone 24 built: the paint
feather's carried presses. While the paint window
stood open and a visit had stood in it, any press
landing inside the window's shown region was
carried across the desk to the feather, which
laid its cell, and the keeping that follows a
visit wrote the canvas back to the disk. The road
never asked which window stood forward. Picking
the kept picture in the files window opens it in
the paint window behind (Stone 26's way), and the
files window's own presses — Stone 49's exchange
row among them — land inside the shown region's
ground; so a press meant for the files window
painted a cell through it, and the re-keeping
that followed overwrote what the exchange had
just done.

The mend is one gate, and nothing more: a press
is carried now only while the paint window stands
forward — the desk's forward reckoning (180) is 6
for the paint window. While another window stands
forward, the press is that window's alone,
exactly as if the paint window stood closed. The
road's other standings stand as they stood — the
drag's exemption, the rest panel's, the shown
region's reckoning — and nothing of Stone 47's
six parts, Stone 48's window, the Shield's
truths, or the exchange itself was touched. The
calculator feather's road (Stone 30) is of the
same shape and keeps it: it carries no keeping
that a stray press could overwrite, and no fault
was found on it; the difference is recorded here
so it stands as a decision, not an oversight.

The mend's own proof (prove-mend49) boots the
shipped disc twice, on two keeping disks laid
byte for byte the same. In the first boot a
picture is painted the bench's way — the carried
presses painting with the paint window forward,
as they must — the files window picks it with the
paint window open behind, and Stone 49's exchange
press is made at the same point of the screen;
the files window answers it alone, in plain
words: "No stick stands in this computer." The
second boot is the control: every step the same,
the press never made. The two disks' picture
keepings — the header sector and the body's three
— are then compared byte for byte, and they stand
identical: the press laid no cell and re-kept
nothing (17 checks in all; the comparison is
guarded against emptiness — the header shows a
picture truly kept, and the body holds the
painting, not the untouched ground). The feather
paint proof passes whole beside it (9 checks),
its carried visits unhindered. One bench note is
recorded honestly: under load, this bench's
harness watching — a screendump and a full-frame
count at every poll — can starve the very rise it
waits for; this proof's first runs timed out so,
at 150 seconds and at 300, while the same
scenarios run alone stood drawn in seconds. The
scenarios now let the machine rise unwatched for
a breath before the watch begins; no check was
weakened for it. Bench proof is bench proof:
nothing here is claimed as witnessed, and Tyler's
witness on the living machine decides, as it
decided for the stones before.

### Stone 49 — The Stick and Disk Exchange

What the keeping disk holds, a stick can now
carry away, and what a stick carries can be
brought home: the files window exchanges a picked
kept thing with a plugged-in stick, in both
directions, in plain words. The files window grew
one row for it — the desk 492 to 496, the new
cell (492) holding the exchange's word, the
window's reckoning of its rows fifteen become
sixteen, and its top row risen one, 31 to 30, to
stand the taller window. While a note or the
picture stands picked, the window's foot carries
two new words, "To the stick" and "From the
stick". Every road answers plainly. To the stick
refuses, in the window, when no stick stands in
the computer, when that name already stands on
the stick (Stone 40's discipline — a copy never
silently overwrites), when the stick's page
already holds its eight, when a picture already
stands on the stick, and when the copy itself
fails; and it answers "Copied to the stick." when
the thing stands copied. From the stick refuses
when no stick stands in, when the stick holds no
note of the picked name, when it holds no
picture, and when the disk would not keep what
was brought; and it answers "Brought in from the
stick." when the thing stands home. The copies
run through scratch blocks of the desk (the
stick's notes at 704, its picture at 1536), so a
source is read and never written by its own
copying; bringing in lands through the keepings
themselves — the picked note's own slot is
refreshed, the picture takes the kept picture's
place — and the roads underneath are Stone 43's
USB roads, as they stand.

One scope reading is recorded as the design
stands, Tyler's to overturn: bringing in works on
the picked thing's twin. A man picks a note on
his disk and brings in the stick's note of the
same name; the picture likewise. A note that
stands only on the stick, under a name his disk
does not hold, cannot be brought in as a new note
— there is no picked thing for it to be the twin
of. The refusal says so plainly, and the wider
road waits for his word, as other roads have.

This stone stands on the mend recorded just
above, and the order matters: the mend was
committed first, alone, and this stone landed on
the mended tree. Without it, the exchange's own
presses painted through the files window and the
re-keeping overwrote the exchange's work, as the
mend's section tells.

The stone's proof (prove-stone49) stands in four
boots and the shells' own byte reckonings, 53
checks whole. Boot 1, on a prepared disk — the
Eastern card and two notes, one of them named —
and a blank stick: the exchange row decodes while
a note stands picked, both notes are copied and
answered, a picture is painted and kept the
bench's way and copied likewise, and the refusals
stand in their plain words, the picture copied
again and the first note copied again; the
stick's own bytes then prove the copies — its
notes page holds the disk's two slots entire,
name tail and all, and the picture's three
sectors stand on the stick byte for byte the
disk's — while the disk's notes page stands byte
for byte as it was laid, the source untouched.
Boot 2 prepares the stick with a keeping of its
own — a note under the second note's name with
other words, and a picture of its own — and
brings both in: the note's words at the window's
foot are the stick's words now, the stick's
picture stands in the picture window in its big
measure at its own cell, and the first note is
refused, the stick holding no note of that name.
The disk's bytes prove what was brought in stands
kept there, and the stick's image stands
byte-identical across the whole boot — bringing
in never writes its source. Boot 3, with no stick
on the bus, hears both presses answered "No stick
stands in this computer." Boot 4, with no hard
disk and a keeper stick carrying its card and two
notes, hears both answered "The stick is this
computer's keeping."

One bench note is recorded honestly, as the
mend's section recorded its own: on the night of
the landing this bench's SeaBIOS wedged at
"Booting from DVD/CD..." again and again on the
stick-carrying boots — the guest spinning, the
handoff never made — while other boots of the
same disc rose in seconds. The proof's boots were
therefore driven through a bench driver differing
from the shipped script only in its boot's
patience: each machine was watched lightly and
relaunched when it wedged, a wedged attempt never
having run the system at all, and every scenario
and every byte reckoning that ran is the shipped
proof's own, word for word (the shipped script
itself, earlier the same evening, carried boot 1
and its byte reckonings whole before a later
boot's rise wedged). No check was weakened, and
no count above comes from the driver — they are
the proof's own checks, all of them landed.

The companions stand whole at their counts: the
disc (14), the EFI door (8 — a first run's one
blank reading of the files icon's name, gone on
the re-run, the door's known flake), Stone 26
(27), Stone 38 (19), Stone 39 (77), Stone 40
(64), Stone 41 (113), Stone 42 (46), Stone 43
(36), Stone 44 (16), Stone 46 (23), the
no-witness proof (40), the feather's start (4),
and the feather's paint (9). Stone 48 stands at
49 of its 50, the one failure its third boot's
held drag — the limit its own section recorded,
the window standing at its first place through
every taking. The rest of the failures are the
bench's and the past's, classified as they stand:
Stone 34's drag census did not complete — its
machine rose and its reckonings waited on drags
the bench's mouse would not carry, as Stone 47's
record shows it failing identically on
unmodified trees; Stone 47's six failures are its
first boot's terminal-drag census, every one
downstream of the drag that never landed, its
standing bench limit; Stone 22's two are readings
downstream of its own drag; Stone 19's two are
its Tab readings, which fail identically on a
pristine Stone 48 tree, control-proven before
this stone was built; and Stones 23, 25, and 33
still carry the nine-choice menu reckoning from
before Stone 46 grew the menu — their logs read
the grown menu's own words in the old list's
places — a small future mend stone's work, named
here so it is not lost, and not this stone's to
fix in passing.

The files window's growth staled the companions'
reckoning of its top row, and they were mended —
proofs 19, 22, 23, 25, 26, 27, 33, 38, 39, 40,
and 48 — the constant carried 31 to 30 and the
comments with it, no check weakened; two of them
(22 and 33) also widen a remnant scan by the same
row, covering more ground, not less. The mending
is recorded with its own fault, found in
verification before the landing: one companion
mend of the first building had silently dragged
the editor's place along in Stones 27 and 40; it
was restored to its true reckoning and both
proofs re-run whole. Stone 48's second boot reads
the picture chip's plate by Stone 39's reckoning
where the taller files window now covers its old
read point whole — a mechanism swapped, the check
itself unchanged, disclosed in prove-stone48's
own header. Bench proof is bench proof: nothing
here is claimed as witnessed, and no real stick
has yet carried the exchange — Tyler's witness,
on a real stick in the living machine, decides,
as it decided for the stones before.

### Stone 50 — Make This Computer a Cardinal

Until now the computer has booted only from
outside itself — from the stick, or from the
disc. The files window's new last row makes the
machine its own: "Make this computer a
Cardinal" — the clearest plain words for what
it does, standing always in the list. The
window grew one row for the door — the desk
496 to 508, the new cells holding the asking's
standing (496), the asking's pick (500), and
the install's word (504) — its reckoning of
its rows sixteen become seventeen, and its top
row risen one, 30 to 29, to stand the taller
window above the bar.

A press on the door opens an asking in Stone
27's shape: "Make this computer a Cardinal?",
and under it the whole of the matter in plain
words — "Cardnull will be copied from the
stick onto this computer's own disk. Your
notes and your picture stay as they are." —
with "Yes, make it a Cardinal" and "Not yet"
to choose between, the pick opening on "Not
yet" so that Enter alone installs nothing, and
Escape putting the asking away. While the copy
runs the window first repaints with its
working word, since the desktop stands still
for the copying.

The making reads the system image from a
plugged-in stick by Stone 43's USB roads — the
running kernel has no driver for the disc
drive, so the disc cannot be its own source —
and the stick is only read, never written. The
image is laid on the hard disk at sector 2048,
past the keeping ground, which is never
touched: the settings card at sector 8, the
notes at 64 onward, the picture at 80 onward
stand exactly as they stood. The copy is
proved by reading back at three places — the
image's sectors 64 and 80 and its last — and
the disk's boot record is written LAST, so a
copy that fails partway leaves the disk as it
was: not a Cardinal, its keeping whole, and
the window saying so. A disk that already
keeps is not written in its keeping at all;
a disk with no keeping is given one from the
sitting's own standings once the system
stands on it, so the desktop the disk boots
to is the desktop that installed it. The
answers stand plainly for every honest case:
"No hard disk stands in this computer."; "This
disk already carries a Cardinal." — a second
making refused, never a silent overwriting;
"No stick stands in this computer."; "The
stick does not carry Cardnull."; "This disk
is too small to carry a Cardinal."; "The
copying did not finish."; the working word
"Making this computer a Cardinal..."; and at
the end "This computer is a Cardinal now."

The boot road is the house's own, taught one
new word: the MBR stub now fills its read from
its own partition entry at the moment of
booting, and the loader, on the sector road,
learns the image's beginning from that entry
before its first translated read. Stick images
carry beginning 0, so the stick's road is
byte for byte the road it always was — the
stick remains fully able to boot and run the
system exactly as before; the install is an
addition, not a replacement. An installed
disk boots by the BIOS door: the EFI loader
is untouched by this stone, so a machine that
can boot only the EFI way still needs the
disc, and Stone 17's honest limit stands. One
guard besides: the typed gate's 'setup' road
now refuses a disk that carries the system,
answering that the disk carries your Cardnull
system and was left as it was, so one typed
word cannot wipe an installed Cardinal's
record and keeping in a sitting.

The stone's proof (prove-stone50) stands in
eight boots and the shells' own byte
reckonings, 74 checks whole. Boot 1, booted
from the disc with the shipped stick plugged
in and a prepared disk fitted — the Eastern
card, two notes, a kept picture — opens the
asking, reads its words, and makes the
Cardinal: the disk's record then stands byte
for byte the stick's own apart from the
beginning it names, the whole system image
stands at sector 2048 byte for byte the
stick's, every keeping sector stands byte for
byte as prepared, and the stick's own file
stands unchanged, hash for hash. Boot 2 boots
the hard disk ALONE — no stick, no disc — to
the same desktop, both notes and the picture
carried over, and a new note is typed and
kept on the disk itself; boot 3, the disk
alone again, finds that note still standing.
Boot 4 asks a second making and is refused in
plain words, the whole disk byte for byte as
before — nothing overwritten. Boots 5, 6, and
7 hear the refusals — no hard disk fitted; a
prepared disk and no stick; a keeping stick
that does not carry Cardnull — each answered
plainly, and each disk left byte for byte as
it stood. Boot 8 boots the shipped stick
alone, and the system rises whole from it, as
it did before this stone.

One bench note is recorded honestly, as the
stones before recorded theirs: this bench's
SeaBIOS wedged at "Booting from DVD/CD..."
all evening on these boots, as on Stone 49's
night — seven of the proof's fifteen attempts
wedged and were relaunched, a wedged attempt
never having run the system at all, and no
count above comes from a wedged attempt. The
copy itself is slow on this bench — some
seven minutes for the whole image over the
emulated USB road — and the desktop stands
still while it runs; both are the bench's
measure, recorded, not hidden.

The companions stand whole at their counts:
the disc (14), the EFI door (8), Stones 3
(14), 4 (12), 5 (14), 6 (13), 7 (7), 8 (21),
9 (32), 12 (16), 15 (30), 16 (29), 18 (11),
24 (24), 26 (27), 32 (16), 38 (19), 39 (77),
40 (64), 41 (113), 42 (46), 43 (36), 44 (16),
46 (23), the no-witness proof (40), the
pointer trail (14), the feather's start (4),
and the feather's paint (9). Stone 17 stands
whole at 20 besides — its one USB boot wedged
three times and landed on the fourth
relaunch, the bench's emulated USB road being
what it is, as its own history records. Stone
48 stands at 49 of its 50, its one failure the
held drag of its third boot, the limit its own
section recorded. Stone 19 stands at 17 of
19, its two failures the Tab readings that
fail identically on a pristine Stone 48 tree,
as Stone 49's section recorded.

The rest of the failures are the bench's and
the past's, classified as they stand, every
one of them control-proven on an unmodified
Stone 49 tree before this stone was
committed, failing there in the same words:
Stones 1 and 2 keep readings of the shell face
from before the desktop rose at Stone 38, and
fail as they failed; Stone 35 asks the built
kernel for a guard word renamed at Stone 45
and has failed since that stone; Stone 20's
'eastern' reading and its Tab cycle, and
Stones 13, 14, 29, 30, and 31's presses on the
grown menu's choices, fail alike on both trees
— the menu reckoning that Stones 23, 25, and
33 carry in full, their choice readings and
the presses downstream of them standing as
Stone 49's section left them, a small future
mend stone's work. The drags fare as drags do
on this bench: Stone 47's six are its
terminal-drag census and Stone 34's eight its
census, both standing classifications; Stone
28's five hang from its large-size drag, and
Stone 22's drag readings failed on the Stone
49 tree tonight as on this one — the bench's
mouse would not carry the held drag on either.
Two proofs the wedge kept from landing whole:
the carried-press mend's second, control boot
wedged in every attempt tonight, its first
boot whole in every landed run; and Stone
49's own — its first boot whole three times
and its second once under this stone's mend,
its third and fourth boots wedged at their
risings in every attempt that reached them.
One more is named so it is not lost: Stone
21's second boot reads the word 'notes' in
the terminal, and that reading fails alike on
the Stone 49 tree — it stood hidden behind
its first boot's failure through two stones,
and is the past's, not this stone's.

The files window's growth staled the
companions' reckoning of its top row, and
they were mended — proofs 19, 21, 22, 23, 25,
26, 27, 33, 38, 39, 40, 48, and 49, and the
carried-press mend's pair — the constant
carried 30 to 29 and the comments with it, no
check weakened. Three of the mends are
recorded with their own care. The editor's
place rides as two-more-than-the-files in
Stones 27 and 40, and the first mending
dragged it along, as Stone 49's first
building had done before: it was restored to
its true reckoning — the editor stands where
it stood, at row 32 — and both proofs re-run
whole. Stone 21's files reckoning had stood
stale since Stone 49 itself grew the window,
its comment still telling the Stone 33 place;
the control run on the Stone 49 tree proved
the staleness older than this stone, and its
FY now reads the window's own first place,
three less than the editor's GY. And Stone
22's dragged place was carried by the same
row as its home place, 21 to 20, with its
press point — a reckoning derived, not
bench-proven, since the bench's mouse would
not carry that drag on either tree tonight;
it is recorded as derived, honestly.

Bench proof is bench proof: nothing here is
claimed as witnessed, and no real hard disk
has yet carried a Cardinal — the install is
proved on this bench's emulated disk, its
copy slow and its desktop still while it
runs, and an installed disk boots by the BIOS
door alone. Tyler's witness, on a real disk
in the living machine, decides, as it decided
for the stones before.

### The Drag Mend (November 27, 2026) — A drag gathers its packets before it paints

Stone 47 healed the drag's painter roads, and
Tyler's witness in UTM (November 25) answered:
the drag still does not work — on any window,
the windows flicker, the mouse is lost, and the
arrow disappears for the drag's whole length.
That witness is the evidence this mend is built
on, and its shape names the mechanism. The arrow
is taken off the glass at the start of every pass
of the main loop and laid again only at the
pass's end, so an arrow gone for a whole drag is
a pass stretched past seeing. What stretched it
stands in the drag's following: every mouse
packet that carried the held window across a cell
boundary paid a whole-window repaint *inside* the
packet gathering, while the packets behind it
waited at the controller. The bench's mouse is
slow and lossy and never fills the keeping, so
the bench never showed it; UTM's pointer is
faithful and fast, the waiting packets overflow
the controller's one-byte keeping, the gathering
loses its place, the button readings go wrong —
and a wrong release fires the drop's whole
repaint, a wrong press takes hold again and pays
another, every window flickering while the
pointer wedges behind repaints it cannot outrun.

The mend moves the painting out of the gathering.
A packet now moves the held window's place
silently — `winmove` writes place fields and
nothing else — and owes the pass one step, paid
once when the gathering ends: `dragstep` washes
the ground the window's *painting* stands on
(kept in the desk at 508 to 515, laid by the
take-hold and by each step, since the standing
place now runs ahead of the painting) and paints
the window at the place the gathering came to
rest. The drop still pays its one whole repaint,
and a dropped drag owes no step. The gathering
itself now costs arithmetic only, however fast
the packets come, so the keeping cannot overflow
behind a repaint, and a pass during a drag holds
at most one window's painting. The mend was
built and proved on the Stone 49 base and then
carried into this tree, where Stone 50's desk
growth set the painted place at 508; its code is
otherwise the mend's own, word for word.

Proof, recorded honestly: the three drag proofs
were run on the mend's tree and on the unmodified
Stone 49 tree as controls. prove-stone22 agrees
check for check (6 ok, the same 2 failures);
prove-stone47 agrees check for check (5 ok, the
same 6 failures, every one the drag itself not
being carried by the bench's mouse); and
prove-stone34 fails on both trees in the same
family (9 checks there, 8 on the control, whose
run failed from the very first drag).
prove-mend49 passes whole on the mend's tree, so
the packet loop's carried-press road is unharmed.
The bench's held drag is a proven limit on
unmodified trees, and by that control comparison
the mend changes nothing the bench can measure —
neither healing nor harm — which is the most this
bench can say: the mend's target is a flood the
bench cannot make. Bench proof is bench proof:
nothing here is claimed as witnessed. Tyler's
witness in UTM, on the delivered disc, decides —
as it decided against Stone 47.

### Stone 51 — The Tunes Window

A fourteenth window, and the desktop learns to
sing. The tunes window stands in the window
reckoning like the picture window before it — no
desktop icon (the icons' column is full), a chip
on the bar, a choice in the start menu standing
after Picture with Rest moved one row lower, and
a word of its own: type **tunes** and it comes
forward. In it stand three hymn tunes by name —
*Amazing Grace*, *Jesus Loves Me*, and *Joy to
the World* — under the plain words "Press a tune,
and it will sing." A press on a tune's row marks
it picked, white on blue as picks are marked
everywhere on this desktop, and the tune sings
through the machine's speaker, note by note, on
the same road the welcome chime takes: the
desktop waits while it sings, as it does for the
chime, and the window says so in plain words.
The tunes are kept as a table of tones and
lengths — quarter, half, and dotted half notes in
eighths — and each note is played by the
speaker's own `playnote` with a short breath of
silence after it. The desk grew sixteen bytes for
the window's standing, its pick, and its place:
516 to 532.

Proof, recorded honestly: the window's opening
by its word, its title, its plain words, the
three tunes' names with *Amazing Grace* standing
picked, the pick moving to *Jesus Loves Me* at a
press and the desktop standing whole again after
the tune's whole reckoned singing length, its
chip on the bar, and its opening from the start
menu's Tunes choice all pass on the bench. The
bench cannot hear the speaker: the singing
itself is proved only by the pick, the wait, and
the desktop's wholeness after it — Tyler's ears
in UTM are the singing's true witness. One check
fails, and it is not this stone's: the drag of
the tunes window by its title bar, and the close
that hangs on the drag's landing place. The
afternoon's debugging walked the failure down —
the same press-and-drag on the *unmodified
Stone 50 tree* leaves the dragged window and the
terminal under it unpainted in the same way, and
a forced whole repaint from a chip press does
not bring the window back at either its old
place or its new one, so the fault stands in the
press road the bench exercises, older than this
stone, and is recorded here for the mend stone
that takes it up. What the bench proves of this
stone, it proves; the drag on real hardware
stands where Tyler's witness left it — with the
Drag Mend, awaiting the delivered disc.

### Stone 52 — The Companion Grows

The second screen (Stone 44) learns a second
page. From its first day the companion showed one
still page — the system's name, the day and date,
the clock's face, and Psalm 127:1 at the foot.
Now the person chooses what stands between that
head and that foot: **the day's verse**, the same
verse the verse window keeps (wrapped at
fifty-six letters to a line, centered, its
reference named under it), or **the kept
picture**, drawn at the companion's own measure —
the picture window's eight-and-forty by seven
cells, each cell twenty-one by forty-two pixels
on a canvas of 1008 by 294, its letters standing
in their cells as they stand in the picture
window. The choice is made in the settings
window, under the plain words "Second screen
shows:", on two rows — "The day's verse" and
"The kept picture" — the picked one white, as
picks are marked everywhere on this desktop; a
press on a row turns the companion at once, when
one stands. The choice is kept as the other
choices are kept: the desk grew four bytes for
it (532 to 536), and the keeping card grew a
companion byte of its own, written by the same
remembering that writes the chime and the print
size, on the disk and on the stick alike. A card
laid before this stone carries no companion byte
and reads as the verse, as the page always stood.
When the picture stands chosen but no picture
stands kept, the verse page stands and says so
plainly at its foot — "No picture stands kept
yet, so the verse stands here." — so the page
never promises a picture that is not there. With
no second screen fitted, nothing anywhere
changes: the choice stands in the settings
window, the desktop is whole, and no companion
is pretended. The clock's minute still turns on
the companion, on either page, as it has since
Stone 44.

Underneath: `paintsecond` now dispatches between
two painters, `paintsecondverse` and
`paintsecondpic`, over a shared head and foot;
Stone 44's `twopaint` is gone, its work taken up
by the head. The second screen's library grew
three hands the picture page needs — `twofillrect`
(a filled rectangle, for the picture's cells),
`twoglyph` (one letter at a chosen scale, for the
letters in the cells), and `twolinepart` (a
stretch of a text, for the verse's wrapped lines,
whose first letter and length travel on the desk
because a text takes two of a call's words). The
moment being painted travels on the second
screen's desk at its 60, laid by every caller —
the call's words are full with the painting's
three blocks — and the painters reckon honestly
with the desk's readers giving every kept number
back unsigned: the no-reading mark laid for the
moment comes back as 4294967295 and is known by
that count, and a clock offset kept below
nothing is set right by hand before the clock's
face and the day's verse are reckoned from it.
The settings window grew three rows for the new
choice (its standing height 16 to 19), and its
laid top moved with the growth — the usual
size's top row 30 to 27, the large print's 14 to
11 — so the proofs of Stones 20 and 28, which
read the window at its old place, were mended to
the new place and the keeping words' new rows,
no check weakened.

Proof, recorded honestly (prove-stone52.sh, four
boots, all passing whole): with a second adapter
and no disk, the companion rises on the verse —
the day's verse for the pinned day read off the
page and checked against the verse table itself,
the clock's face standing at Eastern for the
pinned noon at Greenwich — the settings window
shows the new choice with the verse picked, a
press on the picture's row turns the pick and
the companion answers with the plain word that
no picture stands kept, the verse itself still
standing, and a press back restores the page.
With a keeping disk, a picture painted in Paint
— a Red cell and a Blue — stands listed in the
files window, and a press on "The kept picture"
raises the picture page: both cells at their
companion places, the Red cell's block whole to
its corner, an untouched cell on the canvas
ground, the clock and the Psalm standing in the
page's head and foot. Booting that same disk
again, the companion rises on the picture — the
choice kept on the card across the reboot, the
settings window showing it picked — and the
page is painted again when the minute turns, the
picture whole under the new minute. With no
second adapter fitted, the desktop stands
exactly as before, the choice stands in the
settings window, a press turns the pick, and
there is still no second head. Around it:
prove-iso, the mended prove-stone44 (its page
readings moved to the grown page's own rows),
prove-stone48's first boot, prove-efi, and
prove-featherstart pass; prove-nowitness failed
two checks on a wedged run and passed whole on
its re-run. Four older proofs fail, and control
comparison says they are not this stone's: run
against the unmodified Stone 51 tree, prove-
stone20 fails the same five checks (the word
'eastern' and the Tab road after it), prove-
stone28 the same five (the drag at the large
size and what hangs on it), prove-stone48's
second boot the same three (the start menu's
Picture choice), and prove-stone51 the same
first expect (the desktop never standing — the
bench's SeaBIOS wedge, which that scenario
itself names). Each failure stands exactly
where the older tree left it, recorded here and
not chased; the wider sweep beyond these runs
stands as Stone 51 left it. All of it is
bench-proved only: no real second monitor has
carried this page yet, and Tyler's witness —
two screens on his own desk — is the companion's
true test, still to come.

### Stone 53 — The First Day

The help window (Stone 31) grows from five
pages to eight, and becomes what its first page
now names it: **your first day** — a walk
through the whole desktop in plain words, for
the person who has just sat down at this
computer and knows nothing of it yet. Page one
welcomes and teaches the page-turning itself;
pages two to four walk every window standing
on the desktop — Welcome, Feather, Files,
Settings with its second-screen choice,
Editor, Paint, Verse, Calculator, Help,
Terminal, the Bible (the whole book of Jonah,
in the World English Bible), Shield (the
feathers are checked; there is no switch),
Picture, and Tunes with its three hymns;
pages five to seven teach the words a person
can type, first the words that answer (hello,
time, memory, usb, clear, note, notes), then
the words that open windows, then the rest
(shield, picture, tunes, feather, chime,
eastern, utc, and setup — the disk remembering
your notes, picture, and choices); page eight
teaches moving and resting — dragging by the
title bar, the small x, Tab, Escape, and rest,
shutdown, and restart, with the second screen
showing its verse or its kept picture. Every
claim in the eight pages was checked against
the system's own tables before it was written:
the command table's twenty-seven word-kinds,
the start menu's fifteen choices in their
order, the shield window's own words, and the
Bible's kept text. The words live in
`src/helpwords.nifla` as before — eight pages
of eleven lines, every line at most
thirty-six letters, the window's inner width —
and the painter needed no change, for it had
always painted whatever pages the words hold.

The stone carries a second gift it did not
plan: **a mend to Tab itself**, found by this
stone's proving. The Tab round's search, on
finding an open window, set its count to
twelve of thirteen — so the round stepped once
*past* the window it had found, and whenever
the next window in the round also stood open,
that second window came forward and the first
was skipped. The fault is as old as the round;
it hid because it bites only when two open
windows stand side by side in the round, and
for long no two did at the moments the proofs
tabbed. Stone 38 set the feather window
standing open at the rising, beside the
welcome window, and the bite had teeth from
then on — unseen, because the wider proof
sweep had not run since. It showed itself
when Stone 31's proof, mended for the grown
help words, watched the second Tab bring the
feather window forward instead of the welcome
window, again and again, the round alternating
feather and terminal forever. The search now
leaves the round at the first open window it
finds, as its own comment always promised, and
the code's comment carries the story. (The
round still runs through thirteen windows;
the tunes window, Stone 51, never joined it —
a known gap, recorded here, for a future
stone if Tyler calls for it.)

Proof, recorded honestly (prove-stone53.sh,
two boots, 148 checks, passing whole): the
first boot decodes all eight pages letter by
letter against the words parsed out of
`src/helpwords.nifla` itself — the down arrow
and the foot's More turning them, First page
returning from the last, the up arrow on the
first page turning nothing, Escape closing.
The second boot is the completeness walk: the
menu's fifteen choices decoded in their
order, then every window opened by its typed
word and found standing, and the tunes
window's three hymns named. That walk's first
run failed three checks — welcome, feather,
picture — and all three were faults in the
checks, not the system: a diagnostic scan
found each window standing, its title at a
place shifted by the laying cascade, which
lays each window by what has stood before it;
the checks were re-aimed to find each title
where it truly stands, none weakened.
prove-stone31.sh, mended for the grown words
(its pages now read out of the help words
themselves, its settings places Stone 52's),
passes whole at 166 checks — and its mending
is part of this stone's record: the mend first
rewrote the second-Tab check to expect the
Bible window forward, which the round cannot
give, the Bible standing closed and the round
passing closed windows by; a diagnostic boot
and the proof's own original text showed the
truth, the original check stands restored word
for word, and the Tab mend above is what makes
it pass. Boot 2's two Escape readings were
mended too: the old sample — one pixel turning
black — no longer holds, that ground reading
gray in the grown desktop; the closings are
now read by the window's title leaving its
place, which a diagnostic boot watched happen.

Around it: prove-stone52, prove-iso, and
prove-featherpaint pass on the fixed tree.
Control comparison against the unmodified
Stone 52 tree says the Tab mend healed more
than it was aimed at: prove-stone20 passes
four checks on the Tab road and what hangs on
it that fail on the older tree, prove-stone14
one, prove-stone29 one — those checks had
stood failing, unseen, since the feather
window joined the rising. What still fails
fails identically on the Stone 52 tree and is
not this stone's: prove-stone14 (two checks),
prove-stone20 (the word 'eastern'),
prove-stone21, prove-stone29 (four checks),
and prove-stone51, whose desktop never stands
on its USB-keyboard boot on either tree —
three runs each, the last on a quiet bench;
Stone 52's record named the same failure the
SeaBIOS wedge, but three-for-three says it
wants its own looking, another day. Each
stands recorded, not chased. All of it is
bench-proved only: Tyler's witness in UTM —
the first-day walk read on his own screen,
and Tab walking his windows in their order —
is this stone's true test, still to come.

### Stone 54 — The Drag Healed

The drag is healed, and its killer is named at
last. Tyler had witnessed it three times in UTM
across Stones 50 to 53: take hold of any
window's title bar and the desktop flickered,
the painting corrupted, the mouse was lost —
"the operating system is unusable," his words.
The bench's drags had always been clicks, never
a true press upon a title bar, so the bench
never saw it; and the one witness that did
stand in the record — Stone 51's proof failing
its drag and its close — was read as a stale
proof, not a symptom. Both readings were wrong.

This stone first taught the bench the true
drag: the harness (`tools/pixels.py`) gained
unsettled pointer words, `mousemove_fast` and
`mousebutton_fast`, that pour the pointer's
road at full speed with no settling sleep, and
the proof drove a settled hand as well. Then
the bench watched what Tyler's screen had
shown all along: a plain SLOW press upon the
files window's title bar wedged the machine
inside the press itself — the window washed
mid-repaint and never painted again, the clock
frozen, the keyboard and pointer dead, two
frames seconds apart byte-identical. The moves
alone were innocent; the press was the grave.

The fault stands in the take-hold reckoning
(`src/cardnull.nifla`): the search over the
windows, on a window taking hold, set its
count to fourteen of fifteen — one short of
its bound — so the search went around once
more, took hold of the same window again,
repainted everything, and repeated forever.
The machine never left the press. The idiom
entered at Stone 41, when the search's success
exit changed from the bound itself to the
bound minus one (the Tab round's search, its
twin, kept the true exit, and Stone 53's own
Tab mend is the same lesson learned the other
way); every window added since — the count
growing thirteen to fourteen at Stone 51 —
carried the fault faithfully, and Stone 51's
commit message even records its own proof
catching the drag failing and the close
hanging, the two symptoms of this one root:
a press on a close mark runs the same press
road, and a window already forward that takes
hold of itself hangs the same way. The mend
is one word: the success exit is the bound,
`tries = 15`, as the house pattern always
intended.

Proof, recorded honestly (prove-stone54.sh,
one boot, thirteen checks, passing whole):
the files window is opened by its word and
dragged by settled moves — the title standing
after the pointer arrives, standing after the
press takes hold (the wedge's own moment),
decoded mid-drag at the reckoned place, and
resting after the release at the exact place
the press point's offsets foretell; the help
window is dragged by the fast burst, three
unsettled pours of (200, -288), and found
standing moved up and right, the machine
answering after — Escape closes it; the files
window reopens at the place the drag left it,
is brought forward at that place, and is
closed by its close mark there — the close
that hung since Stone 51 — and opens again at
the same place, the desktop alive throughout.
The proof's own faults on the way are part of
the record: its first runs pressed a stale
title place (the title stands at the window's
left + 1, not + 2) and a close place one cell
right of the mark (the mark stands at the
window's left + wide - 2), and typed its word
while the dragged window still held the keys;
each was found by watching the frames, and no
check was weakened. Around it:
prove-stone53.sh passes whole on the mended
tree (148 checks), so the First Day stands
unharmed by the mend. Control witness: the
same press scenario run against a Stone 49
tree wedges identically — the fault is at
least that old, and Stone 41's diff is where
its idiom changed. All of it is bench-proved
only: Tyler's witness in UTM — a window taken
by its bar, carried, and set down whole, on
his own screen — is this stone's true test,
still to come.

### Stone 55 — The Tunes Sound Again

The tunes are timed again, and the silence is
named. Tyler's witness of November 30 stood in
the record: in UTM the Tunes window's hymns
played silent, though the bench showed speaker
activity and Stone 51's proof passed whole.
The audit walked the whole road — the tune
tables (their packed pitch and length words
read true), the gate bits at port 0x61 (they
stand set while a note is on and clear after,
in BIOS and EFI boots alike), the singing
channel's divisor writes, the press road that
paints the pick before it sings — and found
every stone sound but one: the length of the
waits themselves, which no proof had ever
measured. Measured at last — a word typed
during the singing is only answered when the
singing ends, so the span from the pick's
standing to the answer is the tune's true
sounded length — both hymns stood at 1.4
seconds, identical to a tenth, against reckoned
lengths of ten and a half and six and a half.
The waits were running some five times too
fast, and at that speed a hymn is a scatter of
blips a fiftieth of a second long — and through
a virtual machine's speaker road, blips that
short are swallowed whole.

The root stands in the speaker library's
reckoning (`src/speaker.nifla`), on a stone
laid at Stone 18: the waits latched the timer's
first channel and reckoned its falling count's
wrap at 65536, as the BIOS leaves the channel.
But the language's own bare runtime sets that
channel's divisor to 11932 for its
hundred-a-second tick — the count behind
`ticks()` — before the program's first word
runs, so the count in truth wraps at 11932,
and every wrap fed the reckoning a phantom
53,604 counts that never fell. The mend: the
waits now ride the tick counter itself, the
runtime's own count of its own knock, counts
reckoned to the nearest tick. The stone's own
road here is part of the record: the first
mend watched the counter in a bare spin, and
the language's runaway guard — a loop turned a
million times is halted — stilled the whole
machine at the rising chime, the bench's
registers showing the halt trap itself; the
waits now sleep between knocks by the bare
word `waittick()`, as the keyboard and stick
libraries already sleep. The latching helpers
that served the old road (`pit0count`,
`pit0byte`) are gone; the rest road's two waits
ride the same mend and keep their length.

Proof (prove-stone55.sh, one boot, six checks,
passing whole): the tunes window stands by its
word; a press picks Jesus Loves Me and the
desktop is held 9.2 seconds against its
reckoned ten and a half (the span is read from
the pick's standing to the typed word's answer,
and the check's bounds stand generous at seven
and a half to fifteen); Amazing Grace is held
5.5 seconds against its reckoned six and a
half (bounds four to eleven). The bench still
cannot hear, and this stone claims no hearing:
the singing's length is bench-proved, in the
BIOS boot, and the silence's mechanism is
named and removed. Tyler's ears in UTM — the
hymns at their true lengths, the chime at the
rising — are the true witness, still to come.
One sibling gap was found on this stone's road
and is recorded here for the stones ahead: the
Escape road's chain ends at the picture
window; the tunes window has no Escape close,
though its close mark serves. It joins the
known gaps beside the Tab gap Stone 56 closes.

### Stone 56 — Tunes Joins the Cycle

The tunes window takes its place in the round.
Since Stone 51 the window stood fourteenth on
the face but outside the Tab key's round: the
round's reckoning in the key road
(`src/cardnull.nifla`) still counted thirteen —
its bound, its wrap, and the open-flag reckoning
all ended at the picture window — so Tab passed
the tunes window by forever, and only its word
or a press could bring it forward. The round
now counts fourteen: the search runs while its
count stands under fourteen, the candidate
wraps past fourteen back to one, the fourteenth
place reads the tunes window's standing at desk
516, and the success exit is the bound itself,
fourteen — counted as Stone 54's lesson taught,
the exit one short being the very fault that
wedged the press road. The comment above the
round grows its line: grown at Stone 56 to
fourteen.

Proof (prove-stone56.sh, one boot, seven
checks, passing whole): the tunes window
stands by its word over the rising's three;
the help window stands forward; and then Tab
alone walks the round — the terminal forward
(its title standing again where the help
window had covered it), Tab again past the
closed bible, shield, and picture to the tunes
window forward, the step this stone adds; Tab
on to the welcome, first of the fourteen; Tab
once more to the feather, second — the round
whole at fourteen. The proof's witnesses are
positive ones, and their reason is recorded in
the scenario: the face repaints only what the
new forward window touches, so a behind
window's title keeps its old dress outside
that touch and cannot witness against — the
scenario's first form asked two such negative
witnesses and failed them honestly before the
positive form passed whole. Around it:
prove-stone53.sh passes whole on this tree
(148 checks and the completeness walk), so
the First Day stands unharmed. Bench-proved
only; the round walked by Tyler's own thumb
in UTM is the witness still to come.

### Stone 57 — The Press Road Proven Whole

The press road is proven whole, end to end.
Stone 51's own proof had stood failing since
its stone — its drag and its close the two
checks that would not pass — and Stone 54
named and mended their one root (the take-hold
search's success exit one short, the machine
wedged inside the press itself). What remained
was to watch the whole road run: this stone
changed no system code, and prove-stone51.sh
now passes whole for the first time — boot 1:
the word 'tunes' opens the window forward, its
chip on the bar; a press picks Jesus Loves Me;
the drag carries the window three cells right;
the close mark puts it away, chip and all, the
close that hung from Stone 51 to Stone 54.
Boot 2: the menu stands with Tunes at its
thirteenth choice and Rest last; the menu's
Tunes choice opens the window; Amazing Grace
sings — at its true length now, Stone 55's
mend riding under this proof's own nine-second
wait — and the window stands whole after the
singing, its pick unmoved. Eighteen checks,
two boots, passing whole.

Two changes of the proof's own housekeeping
ride with this stone, both recorded plainly.
The boots travel a new road — the stick image
with the USB keyboard on the xHCI controller —
for the reason Stone 58's record tells in
full: the old CD road never arrived at all, so
nothing in this proof had truly run since the
configuration was set. And build-stick.sh now
appends the bench's qemu-root to the PATH
instead of setting it before: its copies of
the disc tools are bound to a loader this
machine does not give them bare, and shadowing
a builder's set PATH with them stilled the
stick build at xorriso (the build died with
the bare 'command not found' of a program
whose interpreter is absent); the disc's own
build takes its tools from the PATH as given,
and the stick now does the same. Bench-proved
only, as every stone: Tyler's witness — the
drag, the close, the singing — stands where
it stood, his to give in UTM.

### Stone 58 — The USB Keyboard Stands

The USB keyboard stands, and the boot that
would not come is laid at the right door: not
Cardnull's. Stone 51's proof booted the disc
from CD with a USB keyboard on the xHCI
controller, and the machine never rose — the
frame frozen at the firmware's text measure —
read for a long while as a failure of the
system or its USB road, and carried in this
record's debts as the USB-keyboard boot
failure. This stone isolated it step by step
on the bench, and every step is part of the
record. The wedged frame's own memory holds
only the firmware's two lines — 'SeaBIOS' and
'Booting from DVD/CD...' — and the processor
stands in the firmware's own timer handler,
in a polling loop the firmware never leaves.
The controller alone, with no device, boots.
The keyboard on the old UHCI controller boots.
A USB mouse on the xHCI controller wedges the
same; the competing xHCI driver wedges the
same; a six-minute watch never unwedges it.
With no disc to boot, the same firmware and
devices finish their standing and halt in
peace. And the decisive witness: a hand-built
disc whose whole program prints one line and
halts — no Cardnull code anywhere in it —
wedges identically. The trigger is exactly
three things together: this SeaBIOS, booting
from CD, with any USB device on an xHCI
controller. Cardnull's doorman never runs;
nothing in the system could mend it, and
nothing in the system is changed by this
stone.

The mend is a road: the stick image — the
same disc's bytes behind a master boot
record, Stone 17's road — presented as a USB
hard disc, the keyboard still on the xHCI
controller. SeaBIOS survives that road, the
doorman runs, and the desktop rises with the
USB keyboard standing attached. Stone 51's
proof travels it now (Stone 57), every check
unchanged; the keyboard is still a USB
keyboard on the xHCI road, and the system
still has to take the machine up with it
attached. The system's own taking of USB
keyboard input was proven at Stone 32 by the
direct road and was never what failed here.

Proof (prove-stone58.sh, two boots, five
checks, passing whole): boot 1 witnesses the
disease — on the CD road the desktop never
rises in a long watch, and the frame stands
frozen at 720 wide, the firmware's text
measure; boot 2, on the stick road with the
same devices, the desktop rises, the machine
answers the word 'tunes', and the bar's clock
advances. One word for Tyler's own machine:
UTM's firmware is this same SeaBIOS family,
so a CD boot in UTM with a USB device on its
xHCI controller may wedge the same way before
Cardnull's door — his stick boots are
unaffected, and the witness of it, if it ever
stands in his way, is the frozen text frame
itself. Bench-proved only, as every stone.

### Stone 59 — The Stale Proofs Reconciled

The stale proofs are reconciled, every one of
them a proof at fault and the system sound —
and that verdict is earned, not assumed: each
failure was first run against a pristine
Stone 52 tree and a Stone 53 tree, failing
identically there, so no stone of the recent
run made them; and each was then traced to
its place in the system's own code before the
proof was touched. No check was weakened:
every one asserts the same behaviour at its
true place. The four:

prove-stone14 — the press that 'brought the
feather' aimed at (40, 616), the menu's row 38,
where Help now stands; the menu grew (fifteen
choices, its top at row 31) and Feather stands
at row 32. The press is re-aimed to (40, 520),
and the close-mark moves that reckoned from
the old landing are re-aimed with it. The
Escape check that followed was its cascade
and heals with it. The proof passes whole.

prove-stone20 — the word 'eastern' IS answered
('The clock now shows Eastern time. The disk
will remember it.'), but the answer stands in
the terminal, and the settings window stands
forward over the answer's rows; by Stone 38's
paint order an answer never paints over a
window above the terminal, so the proof read
covered ground forever. The scenario now puts
the settings window away by Escape, reads the
answer in the forward terminal, and opens
settings again for the presses that follow.
The proof passes whole.

prove-stone21 — the same shape: the word
'notes' answers in the terminal, and the
editor window stands forward on the
terminal's very footprint. The scenario now
Escapes the editor away before reading the
answer — the notes are the sitting's store,
not the window's, and stand kept. The proof
passes whole.

prove-stone29 — the menu reckoning was the
old nine: Verse read at row 42, where Shield
now stands, the choices read in their old
order from row 37, and the Verse press aimed
at row 42. All are re-aimed at the menu as it
stands — fifteen choices from row 31 in the
painter's own order, Verse at row 37 — and
the close-mark moves re-aimed with the press.
Its second boot had never run in the recent
record at all (the first boot's failure ended
the run before it), and it carried stale
reckonings of its own, found the same way:
the settings window's usual top is row 27,
not 30; its Large row stands at row 39
(pressed at (168, 632)), the window having
grown at Stones 28 and 52; the press now
travels in steps, one great move saturating
the pointer's reckoning and falling short —
the very fault this scenario's first boot
names in its own comments; the settings
window's large-face top is row 11, not 14,
read off the bench from the standing window's
title; and its Escape sample moves to x=936,
the title row's own ground. The proof passes
whole, both boots — the verse at the large
size decoded letter by letter into its exact
WEB wording, as it was written to prove.

One more healing rode along unlooked-for:
Stone 56's widening of the Tab round also
mended this proof's older Tab check (the
welcome brought forward with the verse
behind), which the Stone 52 control still
failed. Bench-proved only, as every stone.

### Stone 60 — The Old Proofs Reckoned True

This stone's first-named subject was the EFI
door, but that door was verified on
November 24, 2026, and stands recorded below;
a stone does not prove again what is proven.
So the stone takes up the mend this record
itself named and left waiting (Stone 49's
own words): the stale menu reckonings of
prove-stone23, prove-stone25, and
prove-stone33 — three proofs written when
the menu held nine choices from row 37,
judging a menu that now holds fifteen from
row 31. All three failed on that staleness
alone (5, 8, and 14 checks on the standing
tree); the system was sound in each, and
each proof is re-aimed at the menu as it
stands — the fifteen choices in the
painter's own order — asserting the same
behaviour at its true place. No check was
weakened. The three:

prove-stone23 — the choices are read at
their true rows and the Files press re-aimed
to (40, 536). One witness had to be renewed
rather than re-aimed: the ground the risen
menu leaves behind was once judged 'plain
black' over the menu's strip, but the
desktop's icons now stand in that strip, so
plain black is no longer the honest witness.
The strip (rows 31–45, the menu's own
footprint) is now compared pixel for pixel
against the same strip captured from the
first desktop the boot drew. The proof
passes whole.

prove-stone25 — boot 1 reads Rest at its
true row, the last of the fifteen. Boot 2's
fault was older and quieter: its files
window place said top row 30 in the code
while its own comment said 32, and the
window stands at 29, as boot 1 reads it —
the heading decode stood one row below the
heading forever. The place is re-aimed to
29; and the word 'files' after the restart's
second rise is given the type–wait–retype
care Stone 51 taught, the first typing being
able to fall inside the rising's own
key-drain. The proof passes whole, both
boots — the note kept before the restart
read back from the disk by the second
rising, letter for letter.

prove-stone33 — boot 1: the menu re-aimed
as above, and three reckonings beneath it
found by reading the bench, not the code's
intentions. The typing line's '>' stands at
row 44, not 45, and is painted late in the
rising, so it is given its own wait before
the first frame is judged. A dragged files
window follows the pointer's travel exactly
— five cells right, ten up from (5, 29)
lands its title at row 19, not the 20 the
scenario reckoned — and its foot shadow
stands at NY + 17, read off the bench's own
pixels. The risen menu's return is given one
retry, the press before it carrying the
pointer far. And Stay's putting-away of the
rest panel is read by the panel's own words
going, the old black-ground sample standing
on the feather window's title bar, which is
gray in its own right once the panel is
gone. Boot 2 carried the same staleness at
the large size, never reached while boot 1
failed: the menu's large top is row 15, not
21, and the files window's large top is row
13, not 15, read off the standing windows.
The proof passes whole, both boots.

With this stone the known-failures list
named at Stone 49 is empty: every proof in
the house passes whole on the bench.
Bench-proved only, as every stone.

### Stone 61 — Escape Closes the Tunes

The gap Stone 55 recorded on its road is
closed. The Escape road's chain of closings
in the key road (`src/cardnull.nifla`) ended
at the picture window: one closing for each
forward window from the welcome to the
picture, and none for the tunes window,
fourteenth on the face since Stone 51. Its
close mark served, but Escape — the key
that closes every other window — passed it
by forever.

The mend is one block in the picture
block's own shape, standing in the chain
immediately after it, and the chain's
header comment now names the tunes window
among Escape's closings. The block clears
the tunes window's open flag (desk 516)
and nothing else of the window's estate:
the pick (desk 520) and the place (desks
524 and 528) are left exactly as they
stand, as the close-mark road leaves them,
so a reopened window finds its pick and
its place as they were left. The first
reckoning is the first windows' own: the
welcome comes forward if it stands open,
else the feather, else the files, else
the settings, else nothing. When none of
those stands open, the fallback reckoning
settles the forward place in its turn —
the picture window first (the new name in
the list, standing where the picture's own
closing could not name it), then the
Shield, the Bible, the terminal, the help
window, the calculator, the verse window,
the paint window, and the editor — each
settling in sequence, so the last-named
open window of the list is the one that
stands forward. One painting of the
windows ends the block, as in every
closing of the chain.

No speaker code stands in this closing,
and the record says why plainly. A hymn
sings synchronously: `playtune` never
polls the keys while it sings, so an
Escape pressed during a hymn cannot
interrupt it — the key waits in the
keyboard's keeping and is read on the
first loop pass after the hymn ends, when
the last note has already been stilled by
`playnote` itself. No other window's
Escape block touches the speaker either.
The stone's honest claim is therefore
this: Escape closes the tunes window
whenever the tunes stand forward and the
desktop is listening — and during a hymn,
the close lands just after the hymn
finishes. Stone 55's own measurement is
the precedent: a word typed during the
singing was only answered when the
singing ended.

The proof (`prove-stone61.sh`, two boots
off the shipped disc) checks the closing
eight ways in its first boot: the desktop
drawn; the word 'tunes' opening the window
forward, its chip on the bar; Escape
putting it away, chip and all; the welcome
— open since the rising, and forward
before the tunes came — standing forward
again in its place, witnessed positively
by its repainted blue title bar (Stone
56's lesson); and the word opening the
tunes a second time, Escape putting it
away a second time. The second boot
exercises the fallback reckoning the
first cannot reach: the welcome and the
feather closed by Escape in turn (the
terminal coming forward in the feather's
place by the shared reckoning of the
first chains), the help window and the
tunes window opened by their words, and
Escape on the tunes leaving the help
window forward — the fallback settles the
terminal first and the help window after
it, and the later settling stands, which
the bench confirms. Eight checks there
too, and the proof passes whole. The
companions were run whole after the
change: prove-stone51 (eighteen checks),
prove-stone55 (six), and prove-stone56
(seven) all pass.

One sibling gap was found on this stone's
road and is recorded here for the stones
ahead, in the same spirit: succession
INTO the tunes window is incomplete in
the Escape chain. The closings of the
eighth through the thirteenth windows
carry fallbacks of their own that never
test the tunes window's flag (desk 516),
so closing one of those windows with only
the tunes also open leaves no window
forward, instead of bringing the tunes
forward in its place. The shared
reckoning after the first chains (windows
one through seven) does promote the
tunes, and the close-mark road's
reckoning does too; only those six
closings' own fallbacks pass it by. It
is named here as a known gap, and not
mended in this stone.

Bench-proved only, as every stone:
Tyler's witness in UTM — the tunes window
closing at his own Escape key — is still
to come.

### Stone 62 — The Succession Made Whole

This stone stands in a set of seven that
this sitting named and surveyed whole, and
the set is recorded here as it now stands:
61, Escape Closes the Tunes (landed); 62,
this stone, substituted as recorded below;
63, Tyler's "The Timer Takes Turns" — found
blocked in the language's bare runtime (no
handler a program may install; callguest a
plain call with nowhere for a forced return
to land) and awaiting its road in the Nifla
repository, its place here taken by the next
documented gap; 64, Feathers With Faces
(Tyler's name; the feather door as it
stands, the int 0x80 door honestly recorded
as not standing in this system); 65, Tyler's
"The First Packet" — measured as a
two-stone road, its first stone (the card
found and named) taken here; 66, Signed
Feathers at the Door; 67, Tyler's "The Quiet
Network Stands Guard" — waiting behind the
packet road, its place taken by the next
documented gap. Each stone's own section
will carry its record when it lands.

Tyler named this stone "The Nineteenth
Proof Made Whole" — the reconciling of
prove-stone19's Tab checks. Before the
stone was cut, that proof was run fresh on
the Stone 60 tree, and it passed whole:
twenty-three checks, PASS on both boots,
its Tab readings sound among the four
windows its scenario opens, which Stone
56's widening of the round never touched.
The named subject was therefore already
done, and this stone takes the next
documented gap instead: the sibling gap
Stone 61's own section recorded.

The gap, in the Escape chain of
`src/cardnull.nifla`: succession INTO the
tunes window was incomplete. The closings
of the eighth through the thirteenth
windows never brought the tunes forward
when it alone stood open besides the
window being closed, so that Escape left
no window forward at all. The shared
reckoning after the first chains does
promote the tunes (desk 516 to the forward
place, 14), and the close-mark road's
reckoning does too; only those six
closings passed it by — both claims
checked against the source at this stone's
cutting, and the closings of the first
seven windows checked with them: they
carry no fallback lists of their own
beyond that shared reckoning.

The six closings shape the gap two ways,
and the mend follows each shape. The
Bible, Shield and picture closings carry
fallback reckonings — single settlings
under one guard, testing the other windows
in descending order — and the tunes test
now stands at the head of each list, in
the lists' own words: `if pget(pixdesk,
516) == 1 { pset(pixdesk, 180, 14) }`,
settled first and overwritten by any lower
open window, exactly as the descending
reckoning intends (the progression the
chain already kept: the Shield's list
prepended the Bible to the Bible's own,
the picture's prepended the Shield, and
the tunes' own fallback, added at Stone
61, begins with the picture). The
calculator, help and terminal closings
carry no fallback at all — a single nested
chain naming only their own windows and
ending at nothing — and each now carries,
after its chain and before its one
painting, the same tunes settling under
the same guard, in the shared reckoning's
own shape, with a comment naming the
stone. Nothing else in the chain was
touched: not the tunes window's own
closing (Stone 61, correct as landed), not
the shared reckoning, and no primary
succession chain.

The proof (`prove-stone62.sh`, two boots
off the shipped disc) covers one closing
of each shape. The first boot brings the
help window forward with the tunes its
only companion — the rising's welcome and
feather closed by Escape in turn, the help
and the tunes opened by their words, Tab
walking to the terminal, Escape on the
terminal leaving the help forward by its
own chain — and Escape on the help then
brings the tunes forward in its place:
eleven checks. The second boot does the
same for the Shield, a fallback closing:
the Shield and the tunes opened by their
words, the terminal closed away, Tab
bringing the Shield forward with the tunes
its only companion, and Escape on the
Shield bringing the tunes forward, the
fallback's new head settling standing
because every later settling names a
closed window: ten checks.

The control was run before the mend, and
it taught its own lesson on the way. The
scenario's first draft witnessed the tunes
title's white letters — and passed whole
on the unmodified tree, for a behind
window's title reads in the same white as
a forward one's; only its bar changes
dress, blue forward and quiet gray behind
(winframe's own rule, Stone 56's lesson
learned again). The witness was changed
to the bar itself, at a plain stretch
clear of the title's letters, and the
control re-run: on the unmodified tree
both boots then failed at exactly the
mended closing, two checks each, every
earlier check passing — no window forward
after the Escape, the tunes standing
behind in gray. After the mend, the proof
passes whole. The companions were run
whole after the change: prove-stone61
(sixteen checks) and prove-stone56 (seven)
both pass.

Bench-proved only, as every stone:
Tyler's witness in UTM — a window of the
eighth through thirteenth closed at his
own Escape key, the tunes coming forward
in its place — is still to come.

### Stone 63 — The Old Drag Censuses Reckoned True

Tyler named this stone "The Timer Takes
Turns" — preemptive scheduling, the timer
taking turns by force, a spinning feather
taken back so another may run. The finding
that moved it is recorded here in full,
because the block is not in this system:
the language's bare runtime owns the
interrupt table whole — every door filled
with a stub that simply returns, the
timer's handler only counting a tick and
returning — and no word exists by which a
program may install a handler of its own.
And `callguest` is a plain call on the
host's own stack, with no saved context
and nowhere for a forced return to land.
A spinning feather therefore cannot be
taken back by anything this system can
write: the timer knocks a hundred times a
second and resumes the spinner every
time, and the language's runaway guard,
when a loop trips it, halts the whole
machine rather than returning it.
Preemption must begin in the language:
first a Nifla stone giving the runtime a
host-registerable timer hook, then a
context door for callguest (the guest on
its own stack, the host's context saved,
a defined landing point), and only then
this system's eviction slice. Until that
road is walked, the stone's place is
taken by the next documented gap, as
Stone 62's was.

The gap is Stone 47's own record: its
terminal-drag census (boot 1) and its
Files owing's payment at the stroke's end
(boot 5) stood "unproven on this bench:
their drags never landed", and boot 5's
mid-stroke check passed vacuously — "no
picture was ever painted for the list to
owe." Stone 54 has since taught the bench
a true press-drag, and Stones 57 and 60
re-proved other drag proofs with it, but
Stone 47's censuses were never re-run.
This stone re-runs them.

The control was run first, whole, on the
standing tree, and each boot run singly
after, and the bench spoke more than the
old record expected. Boot 2 passed whole
(seven checks), as it stood. The rest:

Boot 1 (two checks failed): the drags
land now — Stone 54's road healed the
carriage — and the title and the typing
prompt followed their window truly. What
failed was the answer's reading, at the
new row and again at home: the answer
stands whole at both places, but the drag
leaves the bench's arrow parked at its
own column, and the arrow's patch stands
over the answer's twenty-fifth cell — the
't' of "to" — corrupting that one
letter's reading in frame after frame,
though the cell's own pixels, read with
the arrow gone, match the font exactly.
The mend is the census's own: after each
drop the arrow is parked at the screen's
corner before the rows are read (Stone
51's parking, taken up here). The same
rows, the same words, the same spill and
prompt checks — no check weakened.

Boot 3 (one check failed): the welcome
window's crossing drag was never even
attempted. The scenario pressed at
x=216 and witnessed the hold at x=200,
and both points stand on the title's own
letters — the witness on the 'm' of
"Welcome", whose letter-white the hold's
witness read forever as no-hold — and
the press point parked the arrow on the
title's last letter for the reading after
the drop. The mend takes the press and
its witness on a plain stretch of the
bar at x=300, clear of the letters, in
the manner Stone 62's proof learned. The
same six-row crossing, down and home, is
asserted, and the invitation's lines
stand whole after it, as before.

Boot 5 (three checks failed): the census
had gone stale and vacuous in two places
at once. The files window stands at top
row 29 now (its heading at 31, not the
33 the scenario waited for, so its first
two checks fell together), and its
picture row — the window's gy + 13 —
stands at row 42 at that place, under
the terminal window, where no reading
can reach it: the old census's payment
check was unreadable at its own place,
quite apart from the drag that never
landed in its day. The mend re-aims the
heading to row 31 and drags the files
window up to top row 15 before the
stroke, so the picture row (28 at the
dragged place) stands in the open, clear
of the terminal below and the paint
window above; and the stroke is now
witnessed painted — 972 red pixels
counted in the canvas mid-stroke — so
the list truly has a picture to owe.
Mid-stroke the row still does not stand;
at the button's letting go it stands.
The owing is paid at the stroke's end,
proven at last, and not vacuously.

Boot 4 (two checks failed) showed a true
fault of the system's, and it is fixed
in the system and recorded plainly. With
the paint window open behind the forward
calculator at the same place, a press on
the calculator's '7' key brought the
paint window forward over it, and the
key press was lost whole — isolated on
the bench both ways: the calculator
alone, the same press reckons its 7;
with paint open behind, paint came
forward and the sum stayed 0. The cause
stands in the fresh-press chain of
`src/cardnull.nifla`: the paint window's
shown-cells block took any press inside
its cells forward, with no forward test —
where the packet reckoning above it has
kept Stone 49's rule since that stone
(while another window stands forward,
the press is that window's alone). Both
feather blocks of the chain now keep the
same rule: each reckons the other
window's shown cells in its own figures
and stands aside when the other window
stands forward over them. The scenario
is unchanged, and the neighbouring
roads were re-proven: the calculator
alone still reckons, a painting press
over the behind calculator's keys still
paints and leaves its sum at 0, and the
feather-paint proof passes whole (nine
checks).

The proof (`prove-stone47.sh`, five
boots off the shipped disc) now passes
whole, honestly: boot 1, eleven checks;
boot 2, seven; boot 3, eight; boot 4,
twenty; boot 5, ten — fifty-six in all,
and no check weakened anywhere: every
mend above asserts the same behaviour
at its true place. The companions were
run whole after the change:
prove-stone51 (eighteen checks) and
prove-stone54 (thirteen) both pass.
Two older proofs were run as neighbours
and are reported as they stand, the
same on the unmodified tree as on this
one, so neither is this stone's doing
nor its regression: prove-stone30 passes
fifty of its checks and fails its last two,
the start menu's Calculator choice,
whose reckoning went stale as the menu
grew; prove-stone49's first boot does
not draw its desktop on this bench on
either tree.

Bench-proved only, as every stone:
Tyler's witness in UTM — the terminal's
answers following their window under his
own hand, and the picture's row standing
in the files list at his stroke's end —
is still to come.

### Stone 64 — Feathers With Faces

Tyler named this stone "Feathers With
Faces": a feather that shows its OWN face —
it paints its own window content — and
answers keys, proved on the bench. A fourth
feather rides the disc now, the face feather
(`src/face-feather.nifla`, its own module,
face.fea, its own card at its own head),
received through the same feather door as
its sisters, told apart by the name on its
card (facemark in `src/featherdoor.nifla`).

The name is Tyler's; the door is the one
that stands. The record, stated plainly,
because the stone's first sketch imagined
another: there is NO int 0x80 service door
in this system — no guest tool emits the
instruction, and vector 128 of the host's
interrupt table is the runtime's do-nothing
stub. This stone did NOT build one. The
feather works through the feather door as
it has stood since Stone 5: a card-checked
call at the doorstep (0x200000), the host
carrying each key across the desk as a
number. A real interrupt door is language
work in the Nifla repository, and — host
and feather sharing one privilege level
and one memory — would add no isolation
over the call it replaced.

The build. The feather paints into the
EXISTING feather window's cellblock — no
new window: the region the welcome feather
shows (rows 15–19, cols 14–65 of the
block), in the same white on green. The
two feathers share the window and the
block; each one's opening visit repaints
its own rows whole. Its gifts: gift 1, the
opening visit, paints its whole face —
its name ("I am the face feather."), its
invitation ("Press a letter and I will
answer."), its answer line standing at
"No letter yet.", its count line at none
answered — and lays its keeping fresh.
Gift 2000 plus a letter's byte is a key
visit: the answer line names the letter
("You pressed: X") and the count line
grows by one. The keeping lives in the
painted cells, as the Paint and Calculator
feathers keep theirs, because
placefeather wipes the doorstep and the
heap is fresh each visit: row 0 of the
block, a row no window shows, holds the
count at column 0 and the last letter at
column 1. (One small deviation from the
sketch, recorded here: the count is kept
as the count itself in its byte — the
Calculator feather's way of keeping a
number in a cell — not as a figure, so
the count stands true past nine letters;
the last letter stands as its byte, as
sketched.)

The door's routing grew one mark and one
branch: facemark in the door library, and
in the main body's module-lifting loop a
facemark branch standing BEFORE the
welcome else — an unrecognized carded
feather otherwise falls through and is
treated as the welcome feather, and a face
module routed there would have been
received as its sister. faceimg and
facegot keep the lifted module beside
their sisters, and the lift itself grew a
fifth module's addresses (s4, l4): both
doormen now lay a five-entry module table
— the BIOS doorman stages face.fea at
0x18000, in the free ground above the
calculator feather's claim and below the
stack's top, its 8 KiB claim inside no
other stage's claim, and build-iso.sh's
stage check guards the new stage with the
rest; the EFI doorman reads, lays, and
tables the fifth module the same way.

The host's carrying: the word `face`
(commands.nifla's kind 27) sets faceask =
1, and a receiving at the loop's end,
cloned from the welcome feather's, runs
the visit through the door with the
feather window's own block named as its
screen, sets the window's visited
standing, and repaints window 2 the way
the welcome road does. A host standing,
faceactive, is set when the face feather's
opening visit stands, and cleared when
the welcome feather visits or the feather
window closes (by Escape or by its close
mark). The key diversion stands in the
typing's letter branch beside the
editor's and the naming's: gated on the
face of light, the feather window forward
(the desk's 180 standing at 2), and
faceactive, it resolves the letter by the
existing charFor under the shifts and Caps
Lock as they stand, sets faceask = 2000 +
the letter's byte (textbyte(ch, 0)), and
lets the letter go no further — never to
the typing line. Every other key and road
is untouched, and on the text face the
word `face` answers as its window-bound
sisters' words do: this face has no
windows to open.

The proof (`prove-stone64.sh`, one boot
off the shipped disc at the BIOS door,
the featherpaint harness's letter-decoding)
passes whole, twelve checks: the desktop
drawn; the face shown, and decoded letter
by letter as the FEATHER's own painting —
its name and invitation read true, its
answer line at "No letter yet.", its
count at 0; a sent `a` answered in the
painting ("You pressed: a", the count at
1); a sent `b` answered in its turn
("You pressed: b", the count at 2) — which
can only happen if the keeping survived
in the cells across two separately
card-checked visits; Escape closing the
window, its green panel gone; and `hello`
typed after, answered in the terminal
exactly as always — the diversion fully
gated, leaving no trace when the face is
not forward. The companions were run
whole after the change: prove-stone5
passes (fourteen checks across its boots)
and the featherpaint proof passes whole
(nine checks). prove-stone30 is reported
as it stands: fifty checks pass and its
last two fail — the start menu's
Calculator choice, whose reckoning went
stale as the menu grew — the same result
the unmodified tree gives, control-verified
and recorded at Stone 63; it is not this
stone's regression, and this stone does
not fix it.

Bench-proved only; Tyler's witness still
to come.

### Stone 65 — The Card Found and Named

Tyler named this stone "The First Packet":
wake the e1000 network card, send and
receive one packet, proved. The measurement
that was made of it honestly before the
building began is recorded here, because it
made the road two stones. The PCI walking,
the memory door, and the page-table reach a
network driver needs already stand proven
three times over in this codebase — the UHCI
road's scan (usbkey.nifla's pcifinduhci), the
xHCI road's scan and its memory hands and
mapping (xhcikey.nifla's xpcifind, xmread,
xmwrite, and xmmap), and the second screen's
configuration pair (twoscreen.nifla). What
does not stand anywhere yet is the card's
own driver and a bench peer to answer it:
every proof in the house boots with no
network fitted, so a stone promising the
driver and the packet at once would be
promising two firsts in one breath, against
this chain's measure of one first at a time.
So this stone is the road's first: find the
card, wake it, read its link and its own
address, and tell it in plain words —
retiring every hardware unknown on the
proven patterns. The packet itself — the
rings, and one ARP round-trip to the bench
gateway — is the next stone on the road,
and the Quiet Network waits behind both.

The build. A new library,
`src/netcard.nifla`, in the house pattern:
it owns no globals, and its whole estate
lives in one desk of bytes (16384 taken) the
main body hands it. Its scan walks the PCI
bus for vendor 0x8086, device 0x100E — the
Intel 82540 the emulator offers — adapting
xpcifind's shape: the first base register
read at +0x10, an I/O door rejected, a
64-bit door whose high word is not zero
rejected, and the command word's memory
and bus-master bits switched on. The door's
gigabyte quarter is mapped by xmmap's own
reckoning, copied whole — a quarter already
standing mapped by the xHCI or face road is
left exactly as it stands, as xmmap does —
and the card's registers are spoken through
xmread and xmwrite. The raising then lays
the control register's reset bit and waits
for the card to clear it (bound: one
hundred heartbeats of the machine's tick),
lays the link and autonegotiation bits, and
reads the standing register until its link
bit stands (bound: two hundred heartbeats —
the emulator's link stands without any real
autonegotiation delay, well inside it). The
card's own address is read from its address
registers at 0x5400 and 0x5404, which the
emulator populates itself; the EEPROM road
is not walked. The desk keeps the findings:
found or not, the link standing or not, and
the address's six bytes. The main body
raises the card at the rising, ahead of
nothing that can be held by it — a machine
with no card answers at the scan and rises
unbothered and unhurried beyond those small
bounds. The new word `net` (commands.nifla's
kind 28) tells the standing in the terminal,
in plain words: with a card, its name — an
Intel 82540 network card, told honestly as
the card the bench's emulator offers — its
address as six two-figure groups, and
whether its link stands; without one, that
no network card stands in this machine.

The Shield rewording, and its reason. The
Shield window's standing text said the
Shield "sends nothing anywhere: nothing
about you leaves this machine," and its
heading in the main body said the system
"holds no network and no wire for sending."
From this stone the system CAN name a card,
so the old words would no longer be the
whole truth. The window's lines now read:
"The Shield has no switch. It cannot be
turned / off. It sends nothing, receives
nothing: a / card is only named; nothing of
yours leaves." — every word still true, and
the honesty not weakened: the system sends
nothing and receives nothing still, for no
ring stands yet; a card standing in the
machine is only named. The proof that
decodes the Shield page (prove-stone42's
first boot) was re-aimed at the new words,
asserting the same honesty.

The proof (`prove-stone65.sh`, two boots
off the shipped disc at the BIOS door, the
letter-decoding harness) passes whole, six
checks. Boot 1 fits the card — QEMU's
e1000 on its user network, at the address
52:54:00:12:34:57 the bench set in place of
the house's usual `-nic none`, every other
flag as the house proofs use — and the word
`net` is answered, decoded letter by
letter: the card named, the address groups
reading 52 54 00 12 34 57 exactly as the
bench set them, and the link told as
standing up (four checks). Boot 2, with
`-nic none` as usual, rises whole and
unbothered, and `net` answers that no
network card stands in this machine (two
checks). No boot wedged and none stopped:
both boots came up at the first launch. (A
wedged boot, when the bench's SeaBIOS
leaves one in its 720×400 text mode, is
named by the scenarios and relaunched by
the proof, up to five tries; none was
needed.)

The companions were run whole after the
change. prove-stone53 passes whole (148
checks across its two boots).
prove-stone42 is reported as it stands: its
first boot's Shield lines — the re-aimed
words among them — all read exactly, and
twenty-three of its checks pass, but four
fail at the start button's press and the
three checks that hang on it, so its second
boot is never reached. The same four
failures, in the same place, are given by
the unmodified Stone 64 tree, control-run
for this stone: the fault stands in the
bench or that proof, not in this stone's
change, and this stone does not fix it.

Bench-proved only; Tyler's witness still
to come.

### Stone 66 — Signed Feathers at the Door

Tyler named this stone "Signed Feathers at
the Door", and it serves his direction of
November 7, 2026: every feather carries its
maker's identity and seal in its properties,
and a tampered copy breaks the seal. From
this stone, every feather Cardnull ships
carries two new lines in its card, after
`checksum:` and before the blank line (the
fixed-offset name checks at the card's head
do not shift):

    maker: Cardnull
    seal: <64 lowercase hex digits>

The seal is a keyed SHA-256 seal
(secret-prefix), defined exactly:

    seal = SHA-256( keyphrase bytes
                  || maker value bytes
                  || program bytes )

It is computed at build time by a new tool,
`tools/seal-feather.py`, which `build.sh`
runs immediately after each feather is
compiled — all four shipped feathers
(welcome, paint, calculator, and face).
The card's `bytes:` and `checksum:` lines
stay valid untouched, for they cover the
program bytes only, and the door still
derives the program's start from the card's
blank line. Each sealed feather grows 87
bytes and still fits its stage span: the
welcome feather 4,263 of 6,144 bytes, the
paint feather 7,340 of 8,192 (the tightest
stage, 852 bytes to spare), the calculator
feather 14,372 of 16,384, and the face
feather 6,192 of 8,192. The compiler was
not changed, and nothing in the Nifla
repository was changed: a compiler-written
seal, and feathercheck learning the seal,
are recorded as a later road, not taken.

The door (`src/featherdoor.nifla`) now
requires both lines, well-formed — the
seal exactly sixty-four hex letters — or
the card is damaged and the feather is
refused as before. `cardparse` gives back
three new numbers: where the seal's value
stands, where the maker's value stands,
and how long the maker's value is. The
seal is compared as hex TEXT at its
recorded offset; a 256-bit value is never
parsed into a number. Verification is one
floor beside the FNV reckoning
implementing SHA-256 itself: the
sixty-four round constants as an embedded
`.long` table (the pixface precedent), the
state and the message schedule in stack
scratch, the padding fed as a virtual
stream, the keyphrase bytes as a `.byte`
table inside the floor — the identical
bytes `tools/seal-feather.py` seals with;
if the two ever drift apart, every feather
is refused, and the proof's first boot
fails loudly, which is the guard. The
messages reckoned are at most some
fourteen thousand bytes; the floor
implements the general case of a message
under 2^32 bits, its bit length a single
low word with a zero high word. The order
of a visit stands: the card is read, the
size reckonings made, the FNV checksum
reckoned FIRST (its refusal word and its
plain sentence untouched), then the seal
reckoned — and only then is the feather
laid at the doorstep and called. A seal
that does not match gives back the door's
new return word, 4, and at every one of
the four receiving places in the main body
it is handled exactly as the "not whole"
word is handled — the refusal note sounded
and the Shield's turned-away reckoning
moved — with its own plain sentence per
feather, of the shape: "The feather's
maker's seal does not match, so it was not
let in." No hex, no "SHA-256", and no key
talk stands on the desktop; the mechanism
lives in this record and the proofs only.

The limits, undisguised. The keyphrase
stands in this public source and in the
shipped system, so anyone who reads the
source can seal a feather — the seal
proves these bytes are exactly what
Cardnull's build sealed, against anyone
who does not deliberately re-seal with
Cardnull's own published phrase. It stops
byte-flips, disc corruption, program
swaps, and checksum-forgery — the second
boot's attack, below, which every earlier
door let in. It does NOT stop a determined
re-sealer. It is NOT public-key signing:
no bignum or curve code exists in either
repository, and true maker verification is
a later road. feathercheck does not check
seals yet. A door older than this stone
would still run a sealed feather on its
checksum alone. And a sealed feather that
faults still stops the whole machine, as
every feather's fault always has. The
card word chosen is `seal:` — recorded as
this stone's choice; the definition stands
whatever the line is one day named.

The proof (`prove-stone66.sh`) gates first
and boots three times. The gate, before
any disc is booted: a scratch bare program
built in the proof's work dir, carrying
the feather door as its prelude, runs the
SHA-256 floor over the FIPS 180-4 vectors
— the empty message to e3b0c442…, "abc" to
ba7816bf…, and the 56-byte abcdbcde…nopq
to 248d6a61… (the two-block padding edge)
— painting each hex to the text screen to
be read back: three checks, all passing,
and any mismatch would have failed the
stone before a disc was booted. Boot 1,
the shipped disc: all four feathers are
visited by their words and every visit
stands, and the Shield's reckoning shows
four let in and none turned away (ten
checks). Boot 2, the decisive forgery: a
variant of the shipped welcome feather
with one program byte flipped AND its
`checksum:` line rewritten with the
correctly recomputed FNV-1a over the
tampered bytes, its `seal:` line left
stale — the card reckons true, and every
door before this stone would have let it
in. This door refuses it with the seal's
own plain words, no feather panel stands
in the pixels, and the Shield shows one
turned away and none let in (six checks).
Boot 3, the classic tamper of Stones 5, 9
and 42 — one program byte flipped, the
card untouched — is refused with the
existing "not whole" words, the checksum
still speaking first (six checks). No
boot wedged in the final run.

The companions were run whole after the
change. prove-stone5 passes whole (14
checks across its two boots) and
prove-stone64 passes whole (12 checks).
prove-stone42 is reported as it stands:
twenty-three of its checks pass, and four
fail at its start-button press and the
three checks that hang on it, so its
second boot is never reached — the same
four failures the unmodified tree gives
(control-verified at Stone 65,
pre-existing), not this stone's doing and
not this stone's to fix.

Bench-proved only; Tyler's witness still
to come.

## The EFI door verified (November 24, 2026)

The disc has carried two doors since it was first
laid: the BIOS doorman, whose stage fault Stone 41
set right, and the EFI doorman
(`boot/cardnull-efi.c` and its handover,
`boot/cardnull-efi-hand.S`), which reads its files
into the firmware's own buffers, lays the system's
segments straight from them at their recorded
addresses, lays the module row at 0x300000, and
hands over the same multiboot-shaped table the
BIOS door lays. The EFI door had never been
booted on this bench — every proof drove the BIOS
door — and Stone 41's hunt made the debt plain.

It is paid now. prove-efi.sh boots the shipped
disc under the bench's OVMF firmware (the pair
under ~/qemu-root/usr/share/OVMF, the variables
image copied throwaway so no boot writes anything
that lasts) and proves in eight checks: the
desktop rises at the EFI door; the Files icon's
name reads; the feather window stands; the word
`feather` brings the welcome feather through this
door — its module read from the disc's EFI system
partition — card-checked, painting its own panel,
its own words read on it ("I was checked first,
and I am whole."); the word `bible` opens the
Bible window on its contents page; and Escape
closes it, the feather's panel standing in the
clear again. Nothing at this door proved broken,
and nothing speculative was changed: the one
correction the check carried is a comment in the
handover that still told the stack's place as
"where the BIOS doorman sets his (0x8F000)" — the
BIOS stack moved to 0x3F000 in Stone 41, and the
EFI stack at 0x8F000 is this door's own claimed
page, which the comment now says. Bench-proved,
as every claim here; Tyler's own witness in UTM
stands for both doors alike, still to come.

## The kernel's files

The kernel is built as several files, never one big one — Tyler's
standing rule (November 15, 2026), kept from the first Cardnull OS,
whose kernel stood in twenty files. The seed kernel began the
founding morning as a single file; the same day, at Tyler's word, it
was split by duty, without changing its behavior:

- `src/cardnull.nifla` — the main body: the boot sequence, the
  first-breath lift of what the loader brought, all the system's
  state, the face, the typing line, and the loop that calls the
  libraries. The windows' painting lives here too (Stone 14:
  winframe, onewelcome, onefeather, paintwindows; Stone 19:
  onefiles and filenotetext, the files window and its drawing
  of the kept notes from their bytes; Stone 20: onesettings
  and sechoice, the settings window and its choice rows;
  Stone 21: oneeditor, the editor window and its two ways),
  reading the windows' standing from the pixel face's desk.
  The bar's window chips live here too (Stone 39: chipwin,
  chipname, chipplace, paintchips — the laying reckoned
  once, read by the painter and the pointer alike).
- `src/screenlib.nifla` — the screen library: drawing on the text
  screen's own memory (clearscreen, writeat, paintrow, paintrect,
  scrollanswers).
- `src/clock.nifla` — the clock's face, and the reckoning behind the
  person's time choice (pad2, clocktext).
- `src/bootmods.nifla` — the hands that read what the loader
  brought: the module table and the modules that ride the disc
  (modcount, modstart, modend, modcopyfrom).
- `src/featherdoor.nifla` — the feather door: reading the card at
  the feather's own head, its FNV-1a check, the doorstep, the call,
  and the plain-words refusals (feathermark, cardparse, fnv1afrom,
  placefeather, runfeather).
- `src/commands.nifla` — deciding what a typed word is answered
  with: what kind of answer, the line that answers it, and the
  clock's offset once the word is done (wordkind, wordline,
  wordoffset).
- `src/usbkey.nifla` — ears on the USB road (Stone 6): the UHCI
  host and the HID boot keyboard it wakes, its whole estate in
  one desk of bytes the main body hands it at every asking
  (usbinit, usbpoll, and their helpers).
- `src/xhcikey.nifla` — ears on the modern USB road (Stone 32):
  the xHCI host and the HID boot keyboard it wakes, its whole
  estate in one desk of bytes the main body hands it at every
  asking (xhinit, xhpoll, and their helpers); its small ledger
  hands and its HID translation are the UHCI library's own,
  called as they stand.
- `src/rtclock.nifla` — the real clock (Stone 7): reading the
  machine's own CMOS clock into a block the main body hands
  it, and the calendar reckoning that turns a reading into a
  date in plain words (rtcread, rtcbaseof, datetext, and their
  helpers).
- `src/diskkeep.nifla` — what the system remembers on a hard
  disk (Stone 8): waking the drive, the settings card and its
  reading, the write-back, and the setup clearing
  (diskhere, savedoffset, remember, disksetup). Stone 20
  grows the card by its chime byte (savedchime, rememberall). The notes
  page's carrying is here too (Stone 15: notesload, notesave)
  — a header on sector 64 and one sector to a note.
- `src/font.nifla` — the letters of the face of light
  (Stone 9): the hand-drawn 8×8 bitmap font for the letters
  a person can type, drawn in this file's own comments and
  laid into a block of bytes by fontload.
- `src/pixface.nifla` — the face of light (Stone 9): the
  picture screen's desk and palette, the page-table reach
  to a screen above the waking map, and the drawing —
  fills, letters, whole lines, the wrapped and scrolling
  answers, and the reading of the feather's cells
  (pixbegin, pixfill, pixglyph, pixline, pixprintline,
  cellbyte, and their helpers). The pointer's arrow is
  drawn here too (Stone 13: arrowload, pixsave,
  pixrestore, pixarrow). The bar's ground under the
  window chips is laid here too (Stone 39:
  pixchipground — pixbar's own bands over the chips'
  two spans, and nothing else on the bar).
- `src/mouse.nifla` — the pointer (Stone 13): the PS/2
  mouse's waking and the gathering of its packets into a
  desk the main body hands it, polled once a pass
  (mouseinit, mousepoll, mousedx, mousedy, and the
  controller-door helpers).
- `src/speaker.nifla` — the voice (Stone 18): the PC
  speaker's notes — the timer's singing channel, the
  gate, and the waits read off the timer's falling
  count, bounded twice over (noteon, noteoff, playnote,
  welcomechime, refusenote, and the door helpers).
- `src/rest.nifla` — the resting (Stone 25): the ACPI
  power doors tried in turn (the bench's own first,
  measured from its ACPI tables: the word 0x2000 to
  the door at 0x0604), the reset doors (the keyboard
  controller's reset word, then the reset control door
  at 0xCF9), and the final halt the shutdown fallback
  stands on (powout, powerofftry, cf9out,
  machinerestart, haltmachine). The disk's own flush
  word stands in diskkeep.nifla (ataflush, Stone 25).
- `src/verses.nifla` — the verse window's kept set
  (Stone 29): twelve beloved verses in exact World
  English Bible wording, each with its reference, and
  the day reckoning that chooses among them
  (versecount, versetext, verseref, verseday).
- `src/helpwords.nifla` — the help window's words
  (Stone 31): five short pages of eleven plain lines
  telling how Cardnull works — every window, every
  typed word, moving windows, the menu, and resting —
  each line at most thirty-six letters, so none is
  cut at either print size (helppages, helplines,
  helptext).

The libraries join the main body as preludes at build (build.sh
names them all): files of pure functions — values in as arguments,
results back — because on bare metal a function that reads or
assigns the program's shared variables is given a broken value (see
"Notes for builders"). Every function that moved kept its exact
body; the one piece of deciding that used to live in the main loop
(the command dispatch) now asks the command library its three
questions, and the doing still happens in the body, where the state
lives. The welcome feather (`src/welcome-feather.nifla`) is a separate
program that visits through the door, and is no part of the kernel.

Proven after the split by the full shipped proof set —
`prove-stone3.sh`, `prove-stone4.sh`, `prove-stone5.sh`, and
`prove-iso.sh` all PASS, with readback checks identical to the
same proofs run against the single file before it was split.

## The witness disc

Cardnull OS 2 ships as **one disc and nothing else** — Tyler's word
on the founding morning (November 15, 2026): "we should've built the
iso from day one like the first OS." `./build-iso.sh` lays it, and
since Stone 17 the same disc's bytes also travel as a stick image
beside it (the stick is the disc, not a second system):

- `dist/cardnull-os-2.iso` — 8,949,760 bytes, as built November 15,
  2026 (the disc after the adoption of Nifla's Stone 20: the
  framebuffer kernel with its two windows, its notes that stay,
  and its voice, the welcome feather riding as one file with its
  card at its head, and Cardnull's own loaders at both doors — the
  BIOS bootloader and the EFI loader; no GRUB anywhere on it).
  sha256: `76e5effc47da98e34c2718b8619f80537a0243ef7c96e9b1bdf49ca51d75820f`
  (The ISO file itself is a build product and is not kept in this
  repository; the hash records the disc the proof below was run
  against, and `./build-iso.sh` rebuilds it.)
- `dist/cardnull-stick.img` — 8,949,760 bytes, as built November
  15, 2026 by `./build-stick.sh` from the same tree: the disc
  above with Cardnull's master boot record at its head and the
  BIOS bootloader in the sectors after it (Stone 17).
  sha256: `0ac4adebfeabbe1117058e0b854ad8e5c8b84d603dcb8a3f974792dadb7c30b9`
  (Likewise a build product, not kept in this repository.)

On the disc: the system (`/boot/cardnull.elf`), the settings module,
and the feather itself (`/boot/feather.fea`), its card at its head —
everything Stones 4 and 5 need rides as multiboot modules the loader
brings with the system —
plus `/boot/boot.img`, Cardnull's own bootloader (the El Torito
catalog's BIOS image), and the EFI system partition at
`/boot/efi.img` carrying the EFI door's own loader
(`\EFI\BOOT\BOOTX64.EFI`) and its own copies of the system and the
modules.

The doors, named honestly: **both doors are Cardnull's own** —
the BIOS door its own bootloader since Stone 11, the EFI door its
own EFI loader since Stone 16. No GRUB stands anywhere on the
disc.

**To witness it in UTM:** make a new x86_64 machine, give it
**4096 MB** of memory, attach `cardnull-os-2.iso` as the machine's
CD/DVD drive, and boot. Nothing else is attached — no hard disk,
no second image. **Either firmware works now** — SeaBIOS or UEFI;
for typing, the USB 2.0 arrangement with USB Support **on** (or
the PS/2 keyboard either way), and for a remembering disk,
Stone 8's arrangement in its section above. The desktop comes up
drawn in light, on Eastern time; the words on its invitation line
all work, `feather` included.

Proven by `prove-iso.sh`, booting the ISO file itself as a CD-ROM
(no `-kernel` shortcut) at 4096 MB: the shipped disc shows the
desktop, its carried Eastern choice on the clock (hour 19), the
feather's visit in its color, and `utc` moving the clock for the
session; a variant disc carrying the world's time in its settings
comes up at hour 00 uninvited; and a variant disc with one byte of
the feather flipped refuses the feather in plain words, with the
desktop unharmed.

**The EFI door, attempted the same day and recorded honestly:**
Tyler's new UTM machine uses UEFI firmware, and the disc above has
no EFI door — his first boot of it landed in the UEFI shell. A
hybrid disc was therefore built on the bench (an EFI system
partition carrying GRUB's x86_64-efi build as `\EFI\BOOT\BOOTX64.EFI`,
loading the same kernel and modules) and booted under OVMF. What
was found, exactly: the firmware loads and starts the EFI GRUB
willingly. GRUB built without its video drivers then refuses the
multiboot handoff in plain words on the firmware's screen —
"WARNING: no console will be available to OS / error: no suitable
video mode found." GRUB built with its graphics drivers (all_video,
efi_gop) goes further: it sets an 800×600 graphics mode, loads the
kernel, and hands over — the kernel provably runs (its instruction
pointer sits inside the kernel, in its own code segment) — but the
screen a person sees is black, and the text screen at 0xB8000 reads
back as void (0xFF), because **UEFI offers no legacy text screen at
all, only a graphics framebuffer**, and this kernel paints a text
screen. No loader arrangement can hand a text-mode kernel a text
screen under UEFI; the kernel itself must either reprogram the
video card into text mode (a language boot-stub matter) or draw on
the framebuffer the loader already offers — which is Stone 9's
road, below in the ladder Tyler has set. So the EFI door does not
ship yet: a door that opens onto a black screen is not a door. The
disc keeps its BIOS door (in UTM: a machine whose firmware is
SeaBIOS, or UTM's QEMU backend with BIOS), and the EFI attempt
stands here as the record, to be taken up again when the desktop
is drawn in pixels.

**Taken up again at Stone 9, and healed:** the desktop is now
drawn in pixels, the kernel asks its loader for the picture
screen, and the hybrid disc ships: under OVMF the EFI GRUB hands
over the granted framebuffer (1024×768, exactly as asked), the
desktop is drawn, and the feather visits through that door too —
proven in `prove-stone9.sh`'s fourth boot. The record above
stands as the finding that led here; the door it describes is
open now.

## Notes for builders

- The visible screen of this system speaks **plain words only** — no codes
  and no jargon on the desktop surface. Diagnostics belong in proofs and
  in this README, not on the screen a person reads.
- On bare metal, Nifla functions must not read or assign the program's
  shared (global) variables: measured on the bench, a function that does
  so receives a broken value, while the same variables work correctly in
  the program's main body. Every helper in this system is therefore
  written in the pure style — values go in as arguments and come back as
  results — and all state is kept in the main body. (A finding about the
  language as it stands at Stone 18; the language is not changed from
  here.)
- The language's `disksectors()` reads the drive's status port before
  selecting the drive, and an unselected drive's status reads as
  nothing there — so on a freshly booted machine it answers 0 even
  with a disk fitted, until some transfer has selected the drive.
  Measured both ways on the bench. The disk-era build of Stone 4 met
  this by selecting the drive first with a three-instruction floor
  block; the shipped system attaches no disk at all (see Stone 4) and
  no longer uses the disk tools, but the finding stands about the
  language. A `diskread` or `diskwrite` with no disk fitted still
  stops the machine, exactly as the language's Stone 16 notes say.
  (Also a finding, reported rather than repaired from here.)
- A floor block in a **feather** program that is handed a piece of text
  or a block of bytes is given a desk whose length reads as zero:
  measured on the bench both ways (a host's floor blocks, handed the
  same things, work), and confirmed in the compiler's own generated
  assembly — the feather build never stores the handed values into the
  floor-inputs table the block reads, where the host build does. A
  feather's floor blocks that are handed nothing work, and `say` works,
  so the welcome feather paints with a nothing-handed floor block and
  writes its letters as immediate values, each quoted in its source.
  (A finding about the language as it stands at Stone 18.)
  **Correction (Stone 10, November 15, 2026): this finding did not
  survive re-measurement.** Shape by shape — literals, blocks,
  functions handing their own words onward, joined and returned
  text, text with numbers, the letters themselves read back — a
  feather's floor blocks receive the desk whole, and the generated
  assembly for the handing is the same in both builds. The welcome
  feather is written with handed text now, and the language carries
  a standing proof of the desk (`run-bare-guest-desk.sh` in its
  repository). The words above stand as they were recorded on the
  founding morning; this correction stands beside them.
- The bootloader's module table and the modules themselves are left
  in low memory that the language's heap also claims from above:
  measured on the bench, the table was found overwritten by the
  program's own early text allocations when it was read after them,
  while the module bytes themselves, left higher, survived. This
  system therefore reads the table's addresses into plain numbers
  before allocating anything, and lifts the modules' bytes into its
  own blocks immediately after — the table is never read again.
  (Bench discipline for building on this language's bare target,
  recorded so the next builder does not rediscover it the hard way.)

### Stone 67 — The Picture Drag Reckoned True

Tyler named this stone "The Quiet Network
Stands Guard" — no port listening unless
the system truly needs it, connections
visible in plain words. It waits, and the
record says why: it stands on his "The
First Packet", which a feasibility
measurement made a two-stone road — Stone
65 walked the road's first stone (the card
found and named), and the packet itself
is the next stone on that road. And even
with a packet exchanged, the Quiet
Network's clauses want more beneath them:
an ARP-only exchange holds no ports and
keeps no connections, so the listening
half of the stone waits for a transport
stone (a UDP or TCP exchange) under it.
Its place here is taken by the next
documented gap, as Stones 62, 63, and 65
took theirs: Stone 48's picture-window
drag, which that stone's third boot left
at five of its six checks, the bench's
emulated mouse refusing to carry the held
drag — "whether the drag carries it is
not the bench's to say."

The control was run first, whole, on the
standing tree, and the bench spoke
differently than the old record expected
— in two places at once. Boot 1 passed
whole (seventeen checks). Boot 2 failed
three checks and the proof stopped
there: its menu reckoning had gone stale.
The scenario read the menu as it stood at
Stone 48 — fourteen choices from row 32,
Picture at row 44 — but Stone 55's Tunes
choice grew the menu to fifteen from row
31, so the scenario waited for "Picture"
on Tunes' row, pressed Tunes' row and
called it Picture's, and the chip check
downstream of that press fell with it.
Boot 3, run singly on boot 1's disk
afterward, passed whole — ten checks,
twice run: the drag carries now. Stone
54 healed the carriage in the system
itself, and this scenario already held
the lessons the later stones recorded —
its hold is taken on a plain stretch of
the title bar, clear of the title's
letters; its travel is three cells right
and two rows up, and the window landed at
exactly the travel's reckoning (left 10,
top 28); the arrow is parked before the
picture is read at the new place. No OS
fault stood anywhere in this stone's
work, and no system source was touched.

The mend is boot 2's alone, in its proof
only: the menu re-aimed at its true rows
— fifteen choices from row 31, each
decoded as before, Picture thirteenth at
row 43, Tunes fourteenth gaining its own
decode, Rest last — and the Picture
choice pressed at its true place
(40, 696). The same behaviour is asserted
throughout: the menu's Picture choice
opens the picture window, and its chip
raises it after. Boot 3's scenario is
unchanged; only its header's record was
brought up to date, the old refusal
disclaimer retired in the proof and in
this stone's telling of it. No check was
weakened anywhere.

The proof (`prove-stone48.sh`, three
boots off the shipped disc) now passes
whole, honestly: boot 1, seventeen
checks; boot 2, twenty-seven; boot 3,
ten — fifty-four in all, the picture
following its drag whole to the new
place and nothing of it left at the old.
The companions were run whole after the
change: prove-stone54 passes whole
(thirteen checks), and prove-stone47 —
Stone 63's own proof, there being no
prove-stone63.sh in the house — passes
whole at fifty-seven checks as run
(eleven, seven, eight, twenty-one, ten).

Bench-proved only; Tyler's witness still
to come.

With this stone, the second sitting of
December 8, 2026 stands complete: Stones
61–67 landed locally in one day, on top
of the morning's 55–60, and the ferry of
55–60 to GitHub stands verified; 61–67
await Tyler's word for their own ferry.

### Stone 68 — The First Packet

Tyler's word for the third sitting of
December 8, 2026 was "push all this and
do 7 more stones", and the ferry of
61–67 went up first, stone by stone from
pristine worktrees, and stands verified:
remote main reads Stone 67 (ae61929)
over 66 (cb084b4), 65 (3443089), 64
(2ffc149), 63 (f2c3b8e), 62 (3d46a0b),
61 (1e1c112), over Stone 60 (d975672).
The seven of this sitting are Tyler's
road as the record had named it: 68, The
First Packet; 69, The First Carriage;
70, The Quiet Network Stands Guard; 71,
The Thirtieth Proof Reckoned True; 72,
The Forty-Second Proof Reckoned True;
73, The Forty-Ninth Proof Reckoned True;
74, The Maker's True Signature. Each
stone's own section carries its record
as it lands; these seven stand local
only, awaiting Tyler's word for their
ferry, as 61–67 did before them.

This stone is the packet itself, the
second stone of the road Stone 65
measured: the card's rings laid, and one
packet sent and one received — an
address-asking round trip (the wire's
ARP kind) against the bench peer.

The build stands in `src/netcard.nifla`,
below the raising, and the desk grows
for it: the main body now takes the
network desk at 65536 bytes, and the
packet estate stands in it from a base
place reckoned at the rings' laying —
beyond the mapping's page scratch, on a
256-byte boundary — laid out as a
receiving ring of sixteen rows, a
sending ring of eight, sixteen receiving
buffers of 2048 bytes, and one sending
buffer. The laying (netrings) wipes the
estate, names each receiving row's
buffer, wipes the card's receiving
address book, makes the card's own
address a true receiving address (the
standing bit of its high address
register), tells the card the rings'
places and lengths, and lays the control
words: receiving open to our own address
and the broadcast call, sending open
with its spacing in the card's usual
reckoning. The rings are laid only when
the asking is first made — never at the
rising — so a machine that is never
asked on the wire stands exactly as
Stone 65 left it, its wire silent.

The asking (netask, made by the word
'net' when a card stands) builds one
packet in the sending buffer: a
broadcast call in the address-asking
kind — who holds the number 10.0.2.2,
the near end of the road out, the number
the bench's user network answers for —
sixty bytes, the wire's least whole
packet, carrying only our card address,
our number (10.0.2.15), and the number
asked for. The sending row is laid at
the ring's tail and the tail moved, and
the card sends. The wire is then watched
for the answer within three hundred
heartbeats: the receiving rows are read
for a whole packet not yet reckoned, and
the answer is known by its marks — the
asking kind's number, the answering
word, and the answerer's number the very
one asked for. Its sender's card address
is kept, and the word 'net' tells the
whole standing in plain words, after
Stone 65's three lines: "It called out
on the wire, and was answered." and "The
answer came from " the answerer's
address in the same six two-figure
groups — or, when the bound runs out,
"It called out on the wire; nothing
answered." The desk keeps the reckonings
too: packets handed to the card, and
whole packets received, since the
rising.

The Shield's words were reworded again,
as they were at Stone 65, because the
truth changed: the window's second
standing truth now reads "On the wire it
sends only when you ask, / and what it
sends is only the asking itself." —
every word true: nothing is sent until
the keeper asks with the word 'net', and
the asking carries nothing of the
keeper's. One consequence is recorded
plainly: prove-stone42's first boot
decodes the Shield page, and its
expectations — re-aimed at Stone 65 to
the words of that day — are stale again
against these; re-aiming them belongs
to Stone 72's mend of that proof, and
this stone does not touch it.

The proof (`prove-stone68.sh`, two boots
off the shipped disc at the BIOS door,
the letter-decoding harness) passes
whole, eight checks. Boot 1 fits the
card on the bench's user network and the
word 'net' is answered, decoded letter
by letter: Stone 65's three lines as
before, then the asking told as
answered, and the answerer's address
reading 52 55 0A 00 02 02 — the bench
peer's own address, which the emulator
forms from the number itself (52 55,
then the number's four bytes). Boot 2,
with `-nic none` as usual, rises whole
and unbothered, and 'net' answers that
no network card stands in this machine.
The proving taught two lessons, both
the builder's and not the system's: the
first expectation named the peer's
address 52 54 00 12 35 02 from memory of
another wire, and the bench corrected
it — the emulator's peer answers from
the address above, read off the screen
by a probe that decoded every terminal
row whole; and the first telling line
ran past the terminal's row and wrapped,
so the lines were shortened to stand on
one row each, as every told line in the
house does. The system itself sent and
answered on its first asking.

The companions were run whole after the
change: prove-stone65 passes whole (its
three lines stand as they did, the new
lines after them), and prove-stone53
passes whole (148 checks).

Bench-proved only, as every stone:
Tyler's witness in UTM — the word 'net'
typed by his own hand, the answer told
back to him — is still to come.

### Stone 69 — The First Carriage

The second stone of this sitting: the
first transport on the packet road — a
short message carried to the bench peer
in the wire's carriage kind (the UDP
kind), and the same words carried back.

The build stands at the end of
`src/netcard.nifla`. Stone 68's asking
was generalised to carry it, without
changing its behaviour: the sending of a
packet now goes through one hand
(netlayrow, which lays the sending row
at the ring's tail for any packet), the
address-asking takes the number asked
for as four given bytes (kept at the
desk's bytes 68 to 71, where the
answer's reading looks for them), and
one shared hand (netarpfor) makes an
asking and watches for its answer within
the three-hundred-heartbeat bound.
prove-stone68 passes whole after the
change, its round trip exactly as it
was.

The carriage itself (netcarriage, made
by the new word 'carry', the terminal's
kind 29): the rings laid if they do not
stand, the peer's card address learned
by the same asking Stone 68 makes — the
peer is the near end of the road out,
10.0.2.2 — and then the packet built in
the sending buffer, wearing its three
headings in the wire's order: the card
heading (the peer's address, our own,
the number kind's mark); the number
heading, twenty bytes, with its
reckoning computed honestly over the
heading by the one's-complement rule
(netipcheck); the carriage heading —
our sending door 4000, the peer's echo
door 7, the carriage's length, and its
reckoning left at zero, which the
number kind permits. The words carried
are nineteen bytes, "The first
carriage.", laid also in a kept copy in
the estate, where the answer is matched
against them. The whole packet is
sixty-one bytes. The wire is watched
within the same bound, and the answer
is known by its marks: the number kind,
the carriage kind within it, the sender
the peer we sent to, the carriage
addressed back to our sending door —
and the words carried back matching the
kept copy byte for byte. The answer's
own reckonings are not re-reckoned;
the marks and the matched words are
this stone's proof, and the record says
so. The word 'carry' tells the standing
in plain words: "A carriage went out,
and it came back." and "Its words came
back whole." — or "A carriage went out;
nothing came back." — or, with no card,
that no network card stands in this
machine. The desk keeps the carriage's
standing at field 72.

The proof (`prove-stone69.sh`, three
boots off the shipped disc at the BIOS
door) passes whole, fifteen checks. Its
bench is new to the house and is
recorded: boots 1 and 2 fit the card on
the emulator's socket road in its
listening shape, whose other end is the
scenario itself — the scenario is the
bench peer, answering the asking for
10.0.2.2 from the card address 52 55 0A
00 02 02 (the address the emulator's
own peer used at Stone 68, kept so both
benches tell one truth) and carrying
the carriage's words back. (The
socket road's datagram shape was tried
first and the emulator never delivered
a frame on it on this bench; its stream
shape, frames travelling with a
four-byte length before them, carries
them faithfully, and the scenarios read
and write that framing exactly.) Boot
1: 'net' is answered as at Stone 68,
then 'carry' — the screen tells the
carriage come back with its words
whole, and the peer's own readings are
asserted: the asking received
well-formed, and the carriage received
whole — its number heading's reckoning
verified by the peer, its doors and its
words verified (ten checks). Boot 2:
the scenario's end of the wire listens
and never answers, and both words tell
their honest negatives after their
bounds (three checks). Boot 3, with
`-nic none` as usual, rises whole, and
'carry' answers that no network card
stands in this machine (two checks).

The companions were run whole after the
change: prove-stone68 passes whole
(eight checks) and prove-stone65 passes
whole.

Bench-proved only, as every stone:
Tyler's witness in UTM — the word
'carry' typed by his own hand on a wire
with something on it — is still to
come; this bench's peer is the proof's
own, and no wider wire has carried a
carriage yet.

### Stone 70 — The Quiet Network Stands Guard

Tyler's law of November 7, 2026, laid on
the network road now that a transport
stands beneath it: no port listens
unless the system truly needs it, and
connections are visible in plain words.
This stone's first finding is that the
law was already kept by construction,
and its work is to make the guard stand
where it can be seen and read.

The construction, stated plainly. The
system holds no door open on the wire,
ever: no receiving is set up for
anything unsought, and the wire is read
only in the bounded watches (three
hundred heartbeats) that follow the
system's own speaking, and only for the
answer to that speaking. The rings
themselves are laid only when a keeper
first asks. The carriage's sending door
(4000) is a return address written on
what the system sends, not a door held
open: nothing binds it, nothing waits
on it, and an unsought packet arriving
outside a watch is never even read —
and inside a watch it is reckoned and
passed by unless it bears the answer's
own marks (for the carriage, the very
words sent, matched byte for byte). No
stone of the road needed a listener,
and none was built.

The guard made visible, in two places.
The word 'net', when a card stands, now
tells it after the asking's answer, in
plain words: "Nothing listens on this
wire." and "It speaks only when you ask
it to." — and then the wire's
reckonings since the rising, which the
card road's desk has kept since Stone
68: "Packets sent since the rising: "
and "Packets heard since the rising: ",
each with its number. The Shield
window's second standing truth is
completed to say the whole of it: "On
the wire it sends only when you ask, /
and nothing listens for what may come."
The completion was owed: Stone 68's
wording ("what it sends is only the
asking itself") ceased to cover the
system when Stone 69's carriage began
to send its named words at the keeper's
asking, and this stone sets the line
right rather than leaving it narrow.
As at Stones 68 and 65, prove-stone42's
Shield expectations are stale against
the new words; their re-aiming belongs
to Stone 72, and the Shield's new lines
stand proved by that proof when it is
mended there — at this stone they are
asserted in the source and the window's
painting is unchanged in shape.

The proof (`prove-stone70.sh`, two
boots off the shipped disc at the BIOS
door, on Stone 69's socket-road bench
with the scenario as the peer) passes
whole, seventeen checks. Boot 1 types
'carry' first — told as come back
whole — then 'net', whose whole answer
is decoded letter by letter: the card
named, its address and link told, the
asking answered, the guard's two lines,
and the reckonings reading 3 sent and 3
heard — the carriage's asking, the
carriage, and this asking, each sent
and each answered — proving the
reckonings count the whole rising and
stand where the keeper can read them.
Boot 2, with `-nic none` as usual,
rises whole, and 'net' answers that no
network card stands in this machine.

A fault found on this stone's road,
recorded whole. The proof's first
shape asked 'net' a second time after
'carry', expecting the reckonings at 4
and 4 — and no second answer ever came.
The hunt, by probes that decoded every
terminal row, found the terminal's own
pre-existing fault: the kept answers
region holds eleven lines; printline
scrolls it when a line passes the
bottom (termshift), and the scrolling
itself works — but the word typed AFTER
the region's first scroll is never
answered at all, though the desktop
stands and the clock's face is the only
thing that would tell the time passing.
Control-proved: on the unmodified Stone
67 tree, the word 'time' alone, typed
five times, answers four — the fifth,
after the first scroll, never comes;
the identical five typings on this
stone's tree behave identically. It is
not this sitting's doing (no stone of
68–70 touches the terminal's machinery;
the network words merely write longer
answers, reaching the scroll sooner),
and it is not mended here: it is named
as a gap for a future stone — the
terminal's answering after its first
scroll — and this stone's proof was
shaped to assert nothing past the
scroll, the two answers filling the
region exactly. The companions were
run whole after the change:
prove-stone69 passes whole (fifteen
checks) and prove-stone68 passes whole
(eight).

Bench-proved only, as every stone:
Tyler's witness in UTM — the guard told
to his own typing of 'net' — is still
to come.

### Stone 71 — The Thirtieth Proof Reckoned True

Stone 30's proof of the calculator
feather had stood failing its last two
checks since the menu grew: the proof
is mended, and no check was weakened
and no line of the system changed.

The fault was the proof's reckoning of
the bar's menu, kept as it stood at
Stone 30: nine choices from row 37,
Calculator the seventh at row 43. The
menu grew as windows joined it —
Stones 38 to 55 — to fifteen choices
from row 31, with Calculator the sixth
at row 36 and row 43 standing as
Picture's. So the scenario waited for
Calculator on Picture's row, and then
pressed Picture's row and called it
Calculator's. Control-proved on the
unmodified Stone 70 tree first: fifty
checks passing — every reckoning of
the feather's sums true — and exactly
the two menu checks failing.

The mend re-aims the menu at its true
rows: the fifteen choices decoded in
their standing order (Welcome, Feather,
Files, Editor, Paint, Calculator,
Verse, Help, Settings, Terminal,
Bible, Shield, Picture, Tunes, Rest),
Calculator pressed at its own cell
(40, 584). The same behaviour — the
menu's Calculator choice opens the
calculator window — is asserted at its
true place, and the later choices gain
their own decodes, as Stone 67's mend
of Stone 48's proof did for Picture.

The proof (`prove-stone30.sh`, one boot
off the shipped disc at the BIOS door)
passes whole: sixty-eight checks, the
feather reckoning its sums through the
door exactly as before.

Bench-proved only, as every stone:
Tyler's witness in UTM is still to
come.


### Stone 72 — The Forty-Second Proof Reckoned True

Stone 42's proof of the Shield showing
itself had stood failing since the
menu grew and Stone 70 set the
Shield's lines right: the proof is
mended, its second boot — never
reached while the first boot failed —
is reconciled and passes, and no check
was weakened and no line of the system
changed.

The proof carried two stale
reckonings. Its Shield lines were
Stone 65's words, where Stone 70 had
rewritten the window's last two lines
for a network that truly carries
("On the wire it sends only when you
ask, / and nothing listens for what
may come."); Stone 70's own record
gave their re-aiming to this stone.
And its menu was Stone 48's: fourteen
choices from row 32, Shield the
twelfth at row 43 — where Stone 55's
Tunes choice had grown the menu to
fifteen from row 31, Shield at row 42
and row 43 standing as Picture's. The
scenario waited for Shield on
Picture's row, pressed Picture's row
and called it Shield's, and the two
chip checks behind the menu fell with
it. Control-proved on the Stone 71
tree first: twenty-one checks passing
and exactly six failing — the two
stale lines and the four menu-and-chip
checks.

The mend re-aims both reckonings at
their true words and rows: the
Shield's lines decoded as Stone 70
wrote them, and the fifteen choices
decoded in their standing order,
Shield pressed at its own cell
(40, 680). The same behaviour is
asserted at its true place.

The proof (`prove-stone42.sh`, two
boots off the shipped disc at the BIOS
door) passes whole: forty-seven
checks. Boot 2, reached for the first
time since the failures began, holds
as written: the tampered welcome
feather is turned away at the door,
and the Shield's reckoning tells it —
none let in, one turned away.

Bench-proved only, as every stone:
Tyler's witness in UTM is still to
come.

### Stone 73 — The Forty-Ninth Proof Reckoned True

Stone 49's proof had stood failing its
first boot — the desktop check unmet
after its full wait, and the scenario
then crashing as it tried to read the
frame it was handed. The fault was
never the system's, and this stone's
work is the diagnosis proved, the
proof given the house's wedge
discipline, and the record set true.
No check was weakened and no line of
the system was touched.

The diagnosis, control-proved in a
clone of the Stone 67 tree: the
boot's shape — the CD road with USB
devices standing on the xHCI
controller (the keyboard, and the
stick) — is Stone 58's disease. This
bench's SeaBIOS stills itself on that
road after its "Booting from DVD/CD…"
line, the frame frozen at its 720x400
text measure, before any boot sector
runs, Cardnull's or a stranger's.
The same disc, booted with no xHCI
devices, drew its desktop in under
eight seconds: the rising is healthy,
and no Cardnull code had run in any
of the failures. The unmended proof,
run three times, failed identically
all three — and, having been written
before the house learned the wedge
discipline, it had no name for what
had happened: it burned its whole
150-second wait and then crashed
reading the 720-wide frame.

The mend gives the four scenarios
the house pattern (as Stones 65 and
66 carry it): after the unchanged
150-second desktop wait, a frame
still at the 720 measure is named
WEDGED and the scenario leaves by
exit 2, and prove-stone49.sh
relaunches the boot, up to five tries
in all. A wedged attempt ran no
Cardnull code, so the laid disk and
stick stand exactly as laid for the
relaunch.

And the honest state of the passing,
recorded whole: on this bench, on
the night of this stone, the wedge
fired on every attempt — seventeen
of seventeen in the diagnosis, and
in this stone's own run boot 1
wedged in all five tries, each one
detected cleanly, named, and
relaunched, until the proof spoke
its honest FAIL: boot 1 wedged at
its rising in every try. The mend
itself stands verified — the
detection and the relaunch did
exactly their work, in this run and
in the diagnosis clone's — and the
proof's boots passed whole in
healthier bench windows in Stone
49's own day; but prove-stone49.sh
has NOT passed on this bench
tonight, and this record does not
say it has. Its passing run awaits
a healthier bench window. The
remaining road, if the wedge has
settled on this bench for good, is
Stone 51 and 57's — to travel the
stick image rather than the CD —
but that changes what the proof
travels, and it is Tyler's call,
not taken here.

Bench state only, as every stone:
Tyler's witness in UTM is still to
come.

### Stone 74 — The Maker's True Signature

The first slice of the public-key road
Stone 66 named: every feather's card
now carries a true maker's signature,
and the door knows the line. The
signature is Ed25519 (RFC 8032), made
at build time over the maker line's
value and then the program bytes —
the same stream the seal covers after
its keyphrase — so seal and signature
stand over exactly the same feather.

The keypair stands as a public-key
pair must. The private seed keeps
OUTSIDE this repository, at
~/workspace/os2-scratch/maker-key/
maker-private-key.txt (mode 0600,
made once by tools/make-maker-key.py,
which refuses to make a second while
one stands): a private key written
into a public source is private no
longer, and a signature any reader
can make proves nothing. The public
key stands in the open —
tools/maker-public-key.txt, and in
the feather door's own source beside
the seal's reckoning — where any
reader may hold it: it lets anyone
verify a feather's signature, and no
one forge one. If the maker's key is
ever lost, a new keypair is a stone
of its own, the public key in the
door changed the same day; feathers
signed by a lost key would fail the
new key's reckoning, as they should.

The build signs as it seals:
build.sh runs tools/sign-feather.py
after tools/seal-feather.py for every
feather, and the signing verifies its
own signature against the public key
before laying it in the card. If no
maker's key stands in its keeping
place, the build fails loudly — since
this stone the door counts the
'signature:' line a needed line of
the card, of exactly one hundred
twenty-eight hex letters, and a card
without it, or with one not of that
shape, is a damaged card, refused as
not whole. The door's reading keeps
the signature as hex text at its
recorded place, like the seal.

The proof (`prove-stone74.sh`) passes
whole. Its gates stand on the ground,
before any boot: the Ed25519
reckoning agrees with RFC 8032's
first test vector, and every built
feather's signature reckons TRUE
against the public key over its own
bytes — while the paint feather's
signature reckons FALSE over the
welcome feather's bytes. Boot 1: all
four feathers visit, the Shield at
four let in, none turned away. Boot
2: a welcome feather whose signature
line carries one letter no hex can
hold — checksum, seal and program
untouched — is turned away as not
whole, the damaged card it now is.
The companions were run whole after
the change: prove-stone66 passes
(its seal unforged and unbroken),
prove-stone42 passes, and
prove-stone53 passes.

The limit, undisguised, as this house
keeps its limits — and boot 3 of the
proof asserts it in pixels, so it
stands proved and named rather than
hidden: THE DOOR DOES NOT RECKON THE
SIGNATURE YET. A welcome feather
carrying the paint feather's
signature — a true signature, of the
true shape, over the wrong bytes —
is let in on its seal, which reckons
true, and its visit stands. The
signature in a shipped card today is
the maker's true signature for any
READER to reckon (and the proof's
gate reckons all four), while the
seal remains the door's own guard on
every visit, exactly as Stone 66 left
it — this stone broke nothing of the
seal's. The remaining road is one
named stone: the reckoning at the
door — SHA-512 and the curve's
arithmetic in a floor of the feather
door, spending the public key that
now stands in its source — after
which a signature that does not
reckon true is refused at the door
in its own plain words, and the
maker's hand is proved by the door
itself, not only by its readers.

Bench-proved only, as every stone:
Tyler's witness in UTM is still to
come.

### Stone 75 — The Door Reckons the Signature

The reckoning Stone 74 named as the
next stone on its road, landed: the
feather door now verifies a feather's
Ed25519 signature itself, on every
visit, after the checksum and after
the seal — the natural order, each
reckoning speaking in its place —
and a signature that does not reckon
true over maker‖program is refused
at the door, with its own return
word (5) and its own plain words at
each feather's receiving: "The
feather's maker's signature does not
reckon true, so it was not let in,"
and its sisters for paint,
calculator and face. The Shield
counts a signature refusal as a
turning away, as it counts the
seal's.

The reckoning stands in a new floor
of the feather door, sigok, in the
house's shape beside sealok: it
reads the one hundred twenty-eight
hex letters at the signature line's
recorded place into the signature's
sixty-four bytes (R, then S,
little-endian); it spends the
maker's public key — the same
thirty-two bytes as
tools/maker-public-key.txt, standing
as a table inside the floor — and it
proves the RFC 8032 reckoning whole:
SHA-512 over the stream R ‖ A ‖ M,
where M is the maker line's value
followed by the program bytes (the
very stream tools/makerkey.py
reckons on the ground), the hash
reduced mod L by a plain doubling
reckoning that walks its 512 bits;
S proven less than L; the public
key and R taken onto the curve, y
from the low 255 bits and the top
bit the sign of x, x recovered by
the p ≡ 5 (mod 8) root; and the
cofactorless equation [S]B = R +
[k]A proven in extended
twisted-Edwards coordinates
(a = −1), compared projectively.
The field is the prime 2^255−19,
carried as four sixty-four-bit
limbs and reckoned fully after
every working — a product's rows
folded at bit 255, where 2^255
stands for 19, twice, and the prime
taken away when a sum reaches it.
Stone 66's seal check stands
exactly as it was, still speaking
first in its place; nothing of the
door's older reckonings was
weakened or moved.

The proof (`prove-stone75.sh`)
passes whole, and its gate stands
before any disc is built, as Stone
66's gate taught the house: first
the ground truth proves itself —
tools/makerkey.py agrees with RFC
8032's first test vector — then a
scratch bare program carrying the
feather door as its prelude runs
the door's own sigok floor over
synthetic feather images laid in
memory, the four real feathers'
maker, program and signature taken
from the built feathers. The
verdicts stand 1111000: all four
true feathers reckon TRUE over
their own bytes; the paint
feather's signature over the
welcome feather's bytes, one
flipped program byte, and one
flipped signature letter reckon
FALSE. Boot 1: all four feathers
visit, the Shield at four let in,
none turned away. Boot 2: the
swapped-signature disc Stone 74's
third boot was built on — the
welcome feather carrying the paint
feather's signature, checksum and
seal honest — is now REFUSED with
the signature's words, no visit
standing, the Shield at one turned
away: Stone 74's named limit,
closed in the same pixels that
proved it. Boot 3: the re-sealed
forgery — one program byte flipped,
checksum and seal both honestly
recomputed over the tampered
bytes, the signature left stale —
is refused by the signature alone,
the one reckoning no reader of
this public source can re-make.
The companions were run whole
after the change: prove-stone66.sh
passes (its seal unforged and
unbroken, its refusals still in
their own words), prove-stone53.sh
passes, and prove-stone74.sh
passes with its third boot
re-aimed at the refusal this stone
brings, its header recording the
supersession honestly.

This stone opens a sitting of
nine. Tyler's word "Okay, let's
make seven more stones" named
75–81 as Noki's picks from the
recorded roads — 75 The Door
Reckons the Signature; 76 The
Fresh Dist Delivered; 77 The
Neighbour's Greeting; 78 The
Forty-Ninth Proof Run Anew; 79
The Browser Door Surveyed; 80 The
Feather's Errand; 81 The Whole
House Reckoned True — and Tyler
then added two more of his own
asking: 82 The Desktop Gets Its
Picture and 83 The First Browser.
Nine stones, 75–83, local only,
awaiting his word for their ferry.

Bench-proved only, as every stone:
Tyler's witness in UTM is still to
come.

### Stone 76 — The Fresh Dist Delivered

The dist Tyler boots in UTM had stood
at Stone 53's build of November 30:
every stone since — the healed drag,
the sounding tunes, the feathers with
faces, the whole network road, the
door's seal and signature — stood
beyond his witness, proved on the
bench but not laid where his own
machine could rise on them. This stone
lays the fresh dist from the current
head of the work (Stone 75, 7dd6135),
and changes no line of the system.

The build was the house's own:
`build-iso.sh` and `build-stick.sh`,
each run clean from the Stone 75 tree.
The artifacts stand in `dist/`, where
the house keeps them (they are not
carried in this repository; this
record is their standing word):

- `dist/cardnull-os-2.iso` —
  9,500,672 bytes, SHA-256
  8b44a03434b9a0619677f320a9f05c1
  ed9978451c08925ece3fbc19c191bc
  d50.
- `dist/cardnull-stick.img` —
  9,500,672 bytes, SHA-256
  0430e74664290660e6cdb7e5499641
  b8da4f1db2538e582f1d63f6cac7b1
  16c8.

The bench's word that the fresh disc
rises whole: `prove-iso.sh` passes on
it, its refusal and desktop checks
standing as written. What his witness
can now reach, when he boots it: the
drag of Stone 54, the tunes of Stones
55 and 56, the Escape closings of
Stones 61 and 62, the face feather of
Stone 64, the wire's words — 'net'
and 'carry' — of Stones 65, 68, 69
and 70, and the door's two reckonings,
the seal of Stone 66 and the signature
of Stones 74 and 75.

Bench-proved only, as every stone:
Tyler's witness in UTM is still to
come — and now has a disc to come to.

### Stone 77 — The Neighbour's Greeting

The first true use of the network road
(Stones 65, 68, 69, 70): two Cardnull
instances on one wire exchange a
greeting — one sends, the other
answers, and both keepers read the
exchange in plain words on their own
screens.

The build stands at the end of
`src/netcard.nifla`, and two new words
stand in the terminal: 'greet' (kind
30) and 'attend' (kind 31). 'greet'
lays the rings if they do not stand
and sends ONE greeting carriage: the
card heading addressed to the
broadcast call (the all-ones address
the card's receiving has stood open
to since Stone 68), our own address
as its source; the number heading
from our standing number 10.0.2.15
to the road's broadcast number
10.0.2.255, its reckoning computed
honestly (netipcheck); the carriage
heading with both doors at 4000; and
the words, eighteen bytes, "Peace be
with you." Then it watches — the
carriage's own bound, three hundred
heartbeats — for the answer, known by
its marks: the number kind, the
carriage kind, addressed back to
door 4000, the sender's card address
not our own, and the words exactly
"And also with you." Its tellings:
"A greeting went out, and the
neighbour answered." and "The
neighbour answered: 'And also with
you.'" — or "A greeting went out; no
neighbour answered." — or, with no
card, the same no-card answer 'net'
and 'carry' give.

'attend' lays the rings if they do
not stand and opens ONE bounded
watch — three thousand heartbeats,
longer than the carriage's bound
because a neighbour's keeper must
have time to speak on the other
machine, to walk to it and type
'greet' before the watch runs out —
polling the receiving rows for the
greeting's marks: the broadcast call
or our own card address as its
destination, the number kind, the
carriage kind, door 4000, the words
exactly "Peace be with you.", and
the sender's card address not our
own. On finding it, it answers at
once: a carriage to the greeter's
card address and number, read from
the greeting frame itself (kept at
the desk's fields 84 and 88 and
bytes 92 to 95), door 4000, the
words "And also with you." — then
tells its keeper: "A neighbour
greeted this machine: 'Peace be with
you.'" and "This machine answered:
'And also with you.'" If the watch
ends empty: "No neighbour greeted
this machine." The attend poll
reckons the words at one named place
in the code — THE PAYLOAD KINDS'
PLACE — where a later stone (Stone
80) will add a second kind, a
question, beside the greeting, under
the same watch. The desk keeps the
greeting's standing at field 76 and
the attending's at field 80, and the
heard words in the estate's kept
copy; greetings and answers move the
sent and heard reckonings (fields 40
and 44) as the carriage's packets do,
through the one sending hand and the
polls' one discipline.

Stone 70's law is kept whole, and
the record says exactly how: the ear
opens only at the keeper's word, for
a bound, for one named purpose —
nothing listens unsought or
unbounded. 'greet' listens only after
speaking, for the answer alone;
'attend' is the keeper's own spoken
word opening the one watch. But two
standing texts ceased to be wholly
true once 'attend' stood in the
system, and this house sets its
words right rather than leaving them
narrow, by Stone 70's own precedent.
The 'net' telling "Nothing listens
on this wire." is re-aimed to
"Nothing listens unless you ask it
to." (the line beside it, "It speaks
only when you ask it to.", stands as
it was), and the Shield window's
"and nothing listens for what may
come." is re-aimed to "and it
listens only when you ask it to."
The affected proof expectations are
re-aimed with them: prove-stone70's
boot-1 decode of the 'net' answer,
and prove-stone42's Shield lines, as
Stone 72 re-aimed them before. No
other standing text carries the old
wordings; the Stones 70 and 72
sections above keep them as the
history they are.

A word on the build, recorded
plainly: the greeting's first shape
carried the staged segment's end
past the firmware's wall at 0xA0000
(Stone 43's law), and the build
refused it. The section was therefore
built in shared hands — one building
hand and one polling hand for the
two carriages, the words read by one
byte hand — and the segment now ends
thirty-two bytes below the wall.
Thirty-two bytes: the low ground is
full in earnest now, and the next
stone that grows the system will
need the new staging road Stone 43's
note foresaw. Nothing was weakened
to fit: every mark and telling
stands as designed.

The proof (`prove-stone77.sh`, three
boots off the shipped disc at the
BIOS door) passes whole, twelve
checks. Its bench is new: two QEMU
instances joined by the emulator's
socket road in its stream shape —
instance B listening on the bench
port with the card address
52:54:00:12:34:58, instance A
connecting with 52:54:00:12:34:57,
each with its own monitor socket,
driven by a two-machine harness
(proofs/stone77bench.py, the house's
pixels road generalised to two
machines: type words with sendkey,
read screens by screendump, decode
the kept answers letter by letter).
A wedged boot on either machine
(720x400) is no verdict: the scenario
leaves by exit 2 and the script
relaunches the PAIR, up to five
tries. Boot 1 (the exchange): 'attend'
typed on B, then 'greet' on A — A's
screen tells the greeting answered
with the answer's words, and B's
tells the greeting heard with its
words and this machine's answer
(six checks; each machine types one
word, well inside the kept answers'
region, so Stone 70's recorded
terminal fault is not approached —
and B's first telling, at fifty-four
letters, stands wrapped over two
rows by the terminal's own wrapping,
and is decoded as the joined rows).
Boot 2 (no neighbour attends): the
pair rises, but B's keeper never
types 'attend' — this shape was
chosen over A alone on an
unconnected wire, and the reason is
recorded: it is the stronger check,
proving the answer comes from the
attending and not the wire's mere
population, and it is the truthful
state, B's rings never being laid —
'greet' on A tells its honest
negative after its bound (three
checks). Boot 3: one instance with
`-nic none`; 'greet' and 'attend'
each answer that no network card
stands in this machine, the line
counted standing once, then twice,
so the second word's answer is
proved its own (three checks). The
companions were run whole after the
change: prove-stone65, prove-stone68,
prove-stone69, prove-stone70
(re-aimed) and prove-stone42
(re-aimed) all pass whole.

The honest limit, said plainly: the
bench's wire joins two instances of
the same system on one bench — no
wider wire has carried a greeting.
And both machines stand at the same
wire number, 10.0.2.15, the only
number this road has ever given
itself: on this wire they are told
apart by their card addresses, which
the bench sets. A greeting between
two machines that share a number is
what this stone proves; numbered
neighbours are a later stone's work.

Bench-proved only, as every stone:
Tyler's witness in UTM is still to
come.

### Stone 78 — The Forty-Ninth Proof Run Anew

Stone 73's caveat asked for a healthier
bench window, and this stone ran
`prove-stone49.sh` again, exactly as
Stone 73 mended it, in the fresh window
of this sitting — after Stones 75, 76
and 77 had landed and their own proofs
had passed on the same bench. The
record of the attempt is this stone,
and it is an honest one: the caveat
stands open.

The run, as it happened. The disc was
built and the keeping disk and the
blank stick laid, as the proof asks.
Boot 1 — two notes and a painted
picture copied to a blank stick, and
the refusals — wedged at its rising:
SeaBIOS left the boot in its text
mode, the frame at the 720 measure,
before any Cardnull code ran. The
mend did its work exactly as Stone 73
proved it would: each wedged attempt
was named WEDGED, left by exit 2, and
relaunched — five tries in all, and
all five wedged. The proof spoke its
honest FAIL: boot 1 wedged at its
rising in every try, and went no
further; the later boots were not
attempted, the proof stopping at its
first boot as it is written to.

The wedge's tally on this bench now
stands: seventeen of seventeen in
Stone 73's diagnosis, five of five in
Stone 73's own run, and five of five
today — twenty-seven of twenty-seven
recorded attempts of this proof's
first boot on the CD road with the
USB devices standing on the xHCI
controller. In Stone 49's own day the
same boots passed whole in healthier
windows, and Stone 73 proved the
rising itself healthy — the same disc
with no xHCI devices drew its desktop
in under eight seconds — so the fault
remains where Stone 73 laid it: in
this bench's SeaBIOS, on this road,
and not in the system. But a passing
run is a passing run, and this bench
has not given one: prove-stone49.sh
has NOT passed tonight either, and
this record does not say it has.

The remaining road is unchanged and
still not taken: Stone 51 and 57's —
to travel the stick image rather than
the CD — changes what the proof
travels, and it is Tyler's call. This
stone took no other road and touched
no line of the system or the proof.

Bench state only, as every stone:
Tyler's witness in UTM is still to
come.

### Stone 79 — The Browser Door Surveyed

The browser road was decided on
November 16, 2026: v86 is closed —
it emulates a 32-bit machine only,
with no long mode, and this system
is a 64-bit kernel with no 32-bit
build to fall back to — and the next
road is QEMU compiled to
WebAssembly. This stone surveys that
road whole, runs the first smoke the
bench honestly permits, and records
where the road truly stands. It
builds no page and changes no line
of the system. The survey itself,
with every source fetched and every
log kept, stands at
~/workspace/os2-scratch/stone79-survey.md;
the smoke harnesses and logs stand
beside it (stone79-smoke-*).

The candidates, examined against
evidence. Upstream QEMU 10.1 carries
experimental Wasm support — but
32-bit guests on the interpreter
only; the 64-bit and JIT patch
series were still in review through
the autumn of 2026, so upstream
cannot run this guest in a browser
today. JSLinux and TinyEMU offer
nothing to build on: no source x86
software CPU, no BIOS or ISO boot
path, no embedding terms. Qemu.js
is 32-bit only and has no block
devices. CheerpX emulates a Linux
system-call surface, not a PC, and
stands on proprietary terms. The
chosen port is therefore ktock/
qemu-wasm — Kohei Tokunaga's fork
of QEMU 8.2 carrying the Wasm TCG
(JIT) backend — the only candidate
that runs a 64-bit guest today: a
real qemu-system-x86_64, the same
machine, SeaBIOS ROMs, IDE CD-ROM
and standard VGA the native bench
boots this system with. Its costs
stand recorded plainly: experimental
software on a QEMU 8.2 base; the
fork's master quiet since September
2025 while its upstreaming series
moves; an emulator download of
about forty megabytes; a Wasm
memory ceiling of about 2.3 GB in
the documented build, so the
bench's 4 GB guest cannot be
carried over (the demo's guest runs
at 512M); cross-origin isolation
required for its threads, which on
a static host means the
coi-serviceworker shim; and the
emulator is GPLv2 QEMU — lawful to
serve beside a public-domain system,
with its corresponding source owed
beside it, and never to be mistaken
for the system's own terms.

The smoke — further than expected,
and claimed no further than it
went. The fork ships no releases,
but its demo site serves a complete
build; that prebuilt binary (bench
smoke only — not a distribution
channel) was fetched and run under
this bench's Node, the ROM pack
unpacked by hand after the packager
script's silent failure under ESM,
and the dist ISO then standing on
the bench was booted with the
bench's own shape: -M pc, -boot
order=d, the ISO on the IDE CD
drive, at the demo's 512M. Observed
through the emulator's monitor: the
machine running, and guest memory
at the VGA text address decoding,
at thirty, sixty and ninety
seconds, to "SeaBIOS (version…" —
SeaBIOS rose under the Wasm
emulator and painted its banner,
exactly as on the native bench. And
the honest edge: at every sample
the guest still stood inside
SeaBIOS, paging off, EFER at zero —
the Cardnull kernel was NOT
observed within about ninety-five
seconds. SeaBIOS was visibly
progressing between samples, so the
record is "SeaBIOS up and working,
the boot not completed in the
window watched" — slow or stuck,
this smoke cannot tell. The build's
monitor also has no screendump
command, which names the road's
largest unknown in one line: the
VGA device emulates and the guest
paints, but no path from those
pixels to a browser canvas — nor
from browser keys to the PS/2
devices — is demonstrated anywhere
in the port's materials.

The remaining road, as the survey
lays it: build our own emulator
binary from the fork (or from
upstream, if its wasm64 series has
landed by then), stripped, with the
display question answered in the
build's shape and the GPLv2 source
published beside it; finish the
boot in the Node harness on a
longer clock, the kernel's own
screen — the text face first —
decoded as the success word; wire
the display and input, by an
Emscripten display backend if the
fork carries one or by the
frame-grab pattern a third-party
build of the same fork already
uses; prove the guest memory floor
under the ceiling; and only then a
hosting page, its cross-origin
isolation proved on Tyler's phone
before anything else on it is
believed. Networking through the
in-browser fetch proxy and a
writable disk are later stones
still. The survey's own suggested
split of that road into stones
stands in its file; the numbering
of future sittings is Tyler's and
the road's, not this stone's.

Bench state only, as every stone:
no browser has yet shown this
system's face, and Tyler's witness
is still to come.

### Stone 80 — The Feather's Errand

A guest program uses the network
through the feather door: the face
feather asks its neighbour a
question over the wire and brings
the answer home to its window, in
plain words.

The honesty of the shape stands
first, as the door's record has
always stood: a feather owns no
wire. The compiler refuses machine
tools in a guest build, so the
feather cannot speak on the wire
itself, and it does not pretend
to. Exactly as the host already
couriers typed letters to this
feather, the host couriers the
feather's errand over the wire —
the feather asks and reads; the
host carries. Every visit of the
conversation still passes the
door's whole reckoning — checksum,
seal, and signature (Stones 66, 74
and 75) — as every visit does.

The question and the answer are a
fixed word-pair, as the greeting's
is (Stone 77): the question is
exactly "What is your name?" and
the neighbour's answer is exactly
"My name is Cardinal."

The trigger is Enter. While the
face feather's face stands forward,
letters typed are carried to the
feather and never reach the typing
line, so the line stands empty
there — and Enter on an empty line
in that standing is claimed by no
other window: it is the errand
key, resolved by the host as the
asking visit, gift 3000. The
feather's errand visits, and what
each paints in its window (rows 16
to 19 of the shared panel):

  gift 3000 — the asking visit: the
    question pair stands on rows 16
    and 17 — "My question for the
    neighbour:" and "'What is your
    name?'" — and the answer line
    (row 18) stands at "Asking the
    neighbour...", with the count
    line repainted from the keeping.
  gift 3001 — the answer came back
    whole: row 18 names it, "The
    neighbour answered:", and row
    19 carries the answer's own
    words, "'My name is Cardinal.'"
  gift 3002 — the watch ended
    empty: row 18 says "No neighbour
    answered.", and the count line
    is repainted from the keeping.
  gift 3003 — no network card
    stands in the machine: rows 18
    and 19 say so, "No network card
    stands in this machine," and
    "so the question could not be
    asked."

When the gift-3000 visit stands
(the door's 3), the host runs the
errand on the wire at once, then
carries ONE more visit — 3001,
3002 or 3003 — and only the host's
wire truth decides which: the
feather paints the answer words
only on the 3001 visit, exactly as
it paints a letter only when the
host carries it. Its count of
letters answered is untouched by
errand visits; the keeping gains
one cell for them (row 0, column
2: asked, answered, no answer, no
card), and the count and the last
letter stand where they were.

The errand itself stands in
`src/netcard.nifla`, beside the
greeting's hand — one exchange
hand now walked from three ends.
It broadcasts the question
carriage in the greeting's own
wire shape: the broadcast card
address, our number to the road's
broadcast number, the number
heading's reckoning honestly
computed, doors 4000 to 4000, and
the question's eighteen bytes.
Then it watches the carriage's own
bound, three hundred heartbeats,
for the answer, known by its
marks: door 4000, the sender's
card address not our own, and the
words exactly the answer's twenty
bytes. Its standing stands at the
desk's field 96.

On the neighbour's side, 'attend'
grew its second kind at the very
place Stone 77 named for it — THE
PAYLOAD KINDS' PLACE in the attend
poll: the watch now also matches a
carriage whose words are exactly
the question, under the greeting's
same other marks (the broadcast
call or our own address as its
destination, the number kind, the
carriage kind, door 4000, the
sender not ourselves), and answers
it at once with the answer's
words, addressed to the asker's
card address and number read from
the frame — the same keeping
(fields 84, 88 and bytes 92 to 95)
the greeting uses. The kind heard
is marked at field 100 (1 the
greeting, 2 the question), beside
the attending's standing at field
80, and the tellings follow the
kind: "A neighbour asked this
machine: 'What is your name?'"
and "This machine answered: 'My
name is Cardinal.'" The greeting
kind's behaviour and tellings are
unchanged. The carriage-building,
polling and word-byte hands are
shared by all of it, as Stone 77's
mend left them — the question and
its answer are two more words for
the one byte hand (which == 2 and
3), and the answer's twenty bytes
are carried by the builder's one
length reckoning.

Stone 70's law stands untouched:
the errand speaks only at the
asking — the keeper's Enter,
through the feather — and the
attend ear opens only at its
keeper's word, for its bound. No
Shield or 'net' wording changed;
none ceased to be true.

The stage wall, recorded plainly:
Stone 77 left the staged segment
thirty-two bytes below 0xA0000,
and this stone's honest first
build stood 1,863 bytes over the
wall — the build refused it, as
it must. The fitting was done in
shared hands inside the network
library, and nowhere else: the
carriage's words are now read by
the one byte hand (textbyte, as
the greeting's words already
were), and the carriage's and the
asking's headings are laid in
whole words, as the greeting's
builder already laid them — the
same bytes on the wire, reckoned
once instead of byte by byte.
Nothing was weakened and no check
or telling was cut. The segment
now ends 1,286 bytes below the
wall. The Stones 68, 69 and 70
proofs, whose roads those builders
serve, were run whole again after
the change and pass whole.

The proof (`prove-stone80.sh`,
three boots off the shipped disc
at the BIOS door, on Stone 77's
two-machine bench, proofs/
stone77bench.py unmodified) passes
whole, twenty-one checks. Boot 1
(the errand answered): 'attend' on
B, then 'face' and Enter on A —
A's feather window shows the
question pair and the neighbour's
answer lines, decoded letter by
letter; B's terminal tells the
question kind's two tellings; and
a letter pressed afterwards is
answered with the count at 1, the
errand visits never having touched
it (eleven checks). Boot 2 (no
neighbour answers): B booted but
never attending; A's window shows
"No neighbour answered." and the
count line standing at none (six
checks). Boot 3: A alone with
`-nic none`; the window shows the
no-card telling over its two lines
(four checks). A wedged boot on
either machine (720x400) is no
verdict: the scenario leaves by
exit 2 and the pair is relaunched,
up to five tries, as Stone 77's
proof does. The companions were
run whole: prove-stone77 (the
greeting exchange unchanged),
prove-stone64 (the face feather's
letters and count unchanged) and
prove-stone75 (the door's
reckonings unchanged) all pass
whole.

The honest limit is Stone 77's,
said again: the bench's wire joins
two instances of the same system
on one bench wire, and both stand
at the same wire number, 10.0.2.15
— they are told apart by their
card addresses, which the bench
sets. A feather's errand between
two machines that share a number
is what this stone proves.

Bench-proved only, as every stone:
Tyler's witness in UTM is still to
come.

### Stone 81 — The Stage Stops at the Wall

The whole-house census (the stone
that follows the two repairs)
found the desktop failing to rise
on the q35 machine shape: the
screen stood at the 720x400 text
mode, filled with the system
file's own encoded strings sprayed
in random colors, while the same
disc on the ordinary shape rose in
seconds. This stone is the fault's
healing, and the fault was the
stage map's old disease in a third
dress.

The doorman staged the system file
entire at 0x20000. The file has
grown to 699,112 bytes, so the
staged span ran to 0xCAAA8 —
through the firmware's picture
ground at 0xA0000 (the bytes that
landed in the text buffer are the
spray the census saw) and on into
the ground at 0xC0000 where, on the
q35 laying, the firmware's picture
code stands shadowed in RAM. The
staging overwrote that code with
the file's tail of symbol and
string tables. When the doorman
then asked the firmware for a
picture, the call walked into the
overwritten ground, struck an
invalid instruction, and was
handed back to the same spot by
the firmware's empty exception
door, forever. The desktop never
rose. On the ordinary laying the
same writes are turned away from
the shadow, the firmware stands,
and the machine rises — the fault
wore one shape's face, which is
why it hid behind the bench's
wedge doctrine as long as it did.
Found at the dump level: the
doorman's own cells showed every
file staged and the picture asking
entered and never returned, and
the firmware's entry point read as
zeros where its code had stood.

The segment itself never crossed
the wall — it ends at 0x9FAFA in
the stage, as Stone 43's check
measures it. What crossed was the
staged span, and no check watched
the span. Stone 43's note named
this class and this loader's wall
plainly; the class returned
silently because the check
measured the segment and the
stages, never the span's own end.

The healing is in the staging. The
doorman now stages the system's
head — 8192 bytes, which hold the
ELF header, its program headers,
and the multiboot mark's hunting
ground — reckons the loadable end
from those headers (the greatest
segment offset-plus-size, the very
measure the build's check takes),
and stages the file to that end
and no further. The tail past the
segments, which no reader has ever
read — the copy loop carries only
segments home — never enters low
memory at all. The build's check
learns the same lesson: it now
holds the staged span itself,
sector-rounded as the staging
rounds it, below 0xA0000, and
refuses the build if the span
crosses.

The room that remains is thin, and
this record says so as plainly as
Stone 43's did: the staged span
ends at 0xA0000's very doorstep as
the file stands. A segment that
grows one more disc sector crosses
the wall in the staging, the build
will refuse it loudly, and the
road onward is then the one Stone
43 foresaw — a bounce through
protected mode, proved by the
running kernel standing
byte-identical to its file.

The proof (prove-stone81.sh) boots
the shipped disc at the BIOS door
with no input at all on both
machine shapes. On q35 the
scenario tells the spray screen
from a wedged SeaBIOS screen —
both stand 720 wide, but the spray
is dense with colored letters and
a wedge is sparse — and fails on
the spray, as it failed before
this stone; both shapes now rise
and stand through the no-witness
landmarks. The companion proofs
were run whole on the healed
build: prove-nowitness passes all
five of its boots, the disc and
the stick at both doors on both
shapes.

Bench-proved only, as every stone:
Tyler's witness in UTM is still to
come.

### Stone 82 — The Doorman Asks Again

The census found the stick road
refused: booting the shipped stick
image as a USB hard disc, SeaBIOS
hands off fine, and then Cardnull's
doorman refuses with its own words —
"the disc could not be read as its
own" (prove-stone17, prove-stone51,
and prove-stone58's second boot;
never a pass on a working bench).
The image passes every standing
check, and the disc road and the
IDE-disc road both rise, so the
fault lived only on the USB road.

The first suspect was innocent.
The halted doorman's own cells,
read out of a core dump, showed
the sector measure standing right
— four 512-byte sectors to the
disc's one, the image's beginning
right, the translated packet right
— and the refusal's own trail
showed the failure was a staged
reading of the system file, far
past the door's first questions.
The firmware's own debug voice
named the faltering: "Timeout at
wait_pipe", "USB transmission
failed". SeaBIOS's USB road
falters on scattered single
readings — it refuses a reading it
can make (the refusal carries
AH 0x0C, once 0x04), and it writes
its own reckoning back into the
packet it falters on, the count
zeroed in the halted packet the
bench read. Asked again, the very
same reading answers: in the
traced boots no reading needed
more than three askings, and a
full staging of some 330 readings
completed with a dozen falters
healed on the way.

Why the fault hid: on a quiet
bench the same image boots clean,
in seconds — Stone 17 passed in
its day, and passed again on a
quiet bench during this stone's
own hunt. The faltering is a
chance the bench's load feeds:
under ordinary working load a
strike somewhere among the boot's
hundreds of readings is a
near-certainty, and the cargo's
growth fed it too — the system
file grew from 483,936 bytes at
Stone 41 to 699,112, some 44% more
staged readings, so a possible
strike became a certain one. No
line of the doorman broke; the
road drowned as the cargo grew —
the growth disease of Stones 41,
43, and 81 in a fourth dress.

One boot taught the healing's
second half: its first reading
refused eight plain askings in a
row, the stage still empty when
the doorman gave its refusal — a
faltering read can leave the road
stalled, and asking the same
question of a stalled road earns
the same silence. Between askings
the doorman now wakes the drive
with the disc service's own reset
(AH=0), the knock every bootloader
that asks again knocks with.

The healing, then: the doorman's
reading (read_dap) keeps the
translated packet whole in its own
cells and asks again up to eight
askings in all, laying the packet
fresh from the keeping each time —
for the firmware scribbles on a
faltering packet — and waking the
drive between askings. The stick's
master record, which reads the
loader through the same service,
asks again the same way, its count
and address laid fresh from the
baked measure and the table each
time. Why the firmware's USB road
falters under load is beyond the
bench's proof — its own words name
a transmission timeout and no
more — but asking again is right
on any road: real sticks falter so
when they wake, and a doorman who
asks once and refuses makes the
whole boot a hostage to the road's
worst moment.

The proof (prove-stone82.sh) keeps
Stone 17's structural checks on
the image whole, then boots the
stick as a USB hard disc under
Stone 9's boot-1 checks — the
drawn desktop, the clock's
advance, the feather's visit —
with the first wait's patience
raised to 240 seconds, for each
faltering costs its timeout while
the doorman asks again, and the
first wait stands on the welcome
panel itself so the checks sample
a settled face. Before this stone
the boot died at the doorman's
refusal; it passes now, twice
running on the quiet bench, and
the companions pass whole on the
healed build: prove-stone17,
prove-stone81, and prove-nowitness
with all five of its boots. Under
a deliberately saturated host the
rising can still be slow — those
are the firmware's timeouts, not
the doorman's refusals — and the
census stone that follows reckons
the older proofs' patience on this
road.

Bench-proved only, as every stone:
Tyler's witness in UTM is still to
come.
### Stone 83 — The Whole House Reckoned True

The census was to have been Stone
81. The spray took that number,
and the stick took 82, so the
census stands here, third in line
— the renumbering is the record's
own honesty: the repairs came
first because the house could not
be reckoned while it was broken.

Stone 81's census had run the
whole house — seventy-one proofs —
and brought back 51 standing and
20 fallen. This stone took every
fallen one up in turn, classed
its falling, and reckoned it; then
ran the whole house again, every
proof in the house, the new ones
of Stones 81 and 82 among them:
seventy-three proofs, run one by
one, each verdict written to its
record as it landed.

The fallen, by their classes:

The menu's geometry. Stone 51's
Tunes grew the menu to fifteen
choices and its top row rose from
32 to 31; the proofs that pressed
its choices by their old rows
(stone46, stone41, stone13) were
re-aimed at the menu as it stands,
Tunes named in their reckonings.

The first-frame arrow races. A
frame can stand before the arrow
is painted in it, and two proofs
sampled such frames: pointertrail
took its reference picture from a
frame the rising had not finished
— the census's run caught the
arrow half-painted and charged
the drag with its unfinished edge
— and stone13's first check looked
for a desktop the arrow had not
yet entered. Both now wait on the
arrow itself; pointertrail waits
further, on the arrow's patch
standing settled, unchanged
between two samples, for both of
its pictures.

Wording and layout, honestly
grown old. Stone 1's proof read
the text face of another decade:
it greets at row 4 now, and gives
its memory when asked — the proof
asks, and reads the answer's own
numbers and their agreement.
Stone 2's invitation names more
words than it did, and its 'clear'
now clears and redraws the face
by design; the proof judges the
redrawn face, not the bare screen
it once expected.

Single samples of plain words.
Stone 8, stone 15, and stone 9's
third boot read a window's offer
from the greeting's first frame;
the offer is painted after the
greeting, and a first frame can
stand without it. Each now waits
on the offer itself, as stone43's
proof already did. Stone 28's
typing-line check read the
terminal's foot from the first
bar-blue frame, which can stand
before the foot is painted; the
check has its own wait now, as
the identical checks in stone33
and stone38 always in effect had.

The stale harness. Stone 35's
proof read a compiler cell —
__guard_passes — that the kernel
no longer lays down. It is
reckoned as Stone 45 reckoned
stone34's proof in the same
straits: the number is gone, and
the property it stood for is
checked directly — the welcome
window hashed before and after
the press must stand pixel for
pixel, and it does.

The measuring tools themselves.
A scenario that sampled a frame
at the firmware's text measure
could walk off the frame's end
and die with an IndexError,
reporting a crash where a verdict
belonged. pixels.py's pixel() now
answers None beyond the frame's
edge, and the band reckonings in
stone 9's and stone 82's scenarios
are bounded by the frame's own
measure the same way.

The drags — the census's
undiagnosed three, with stone 28
beside them. Dragging itself was
never at fault: Stones 54, 56,
and 67 prove it sound, and the
dumps proved it again. Stone 34's
presses stood at the files
window's old first place — Stone
50 grew the window's list and its
place rose from row 31 to row 29,
and the presses fell in the
window's body, where no hold is
taken — and its welcome drag
truly landed, three cells right,
while its own measuring eye stood
covered: the proof parked its
pointer back on the press point,
which the drag had carried the
title's first letters to, and
read the arrow's pixels for the
title and found none. The presses
are re-aimed at row 29 and the
pointer is parked on the bar's
empty stretch. Stone 22's press
stood one row low in the same
way — at the bar's second row,
below the one row the drag's
reckoning reads — and fell
through into the feather window's
panel reach behind, and asked the
feather to visit instead of
taking the files window: the
snapshots showed the visit, the
files window standing unmoved
under the feather and the
terminal. Its press stands in the
taking-hold row now, and the drag
is taken in takings — judged by
where the window stands after the
drop, and taken again from the
window's own decoded place, the
discipline Stones 34 and 46 keep.
Its close-mark check sampled the
feather window's title bar for
black; when the files window
closes the feather comes forward
and its bar stands lit there, and
the close is now judged by the
window's absence and its vacated
ground standing plain. Mend49's
spray question was Stone 81's to
answer, and its proof stands
green in the reckoning.

The bench's own weather. Stone
49's wedge doctrine stands as
Stone 78 left it — its proof
relaunches a wedged boot five
tries and reports honestly. Stone
50's CD boots met the same wedge
and now carry the same relaunch,
its scenarios naming a wedged
boot by exit 2, Stone 66's
pattern; its stick boot carries
it too. Stone 17's stick boot is
given stone 82's patience, for
the healed road is slow when the
firmware falters. Stone 58's
first boot is the wedge's witness,
and the mirror reckoning is its
due: a boot that rises witnesses
nothing, and is relaunched to
witness, eight tries. And stone
74's proof had lost its execute
bit somewhere along the road; it
is restored.

The reckoning: seventy-two proofs
stand green. One stands
no-verdict, and it is the bench's,
not the house's: stone58's wedge
did not occur — not in eight
tries on a quiet bench, nor in
eight more under load, twenty-one
clean rises in all. The wedge is
the firmware's behavior, witnessed
and named at Stone 58; its absence
on a given day judges nothing in
Cardnull, and the proof was not
bent to pass on a rise. Its stick
half is covered by stone17 and
stone82, both green. No check in
the house was weakened to reach
this tally: every reckoning above
re-aims a proof at the system as
it truly stands, or gives a wait
its proper object, or names the
bench's weather for what it is.

Bench-proved only, as every stone:
Tyler's witness in UTM is still to
come.

### Stone 84 — The Desktop Gets Its Picture

The desktop's ground was plain
black from the first day of the
face of light — every window, the
bar, the invitation, all standing
on darkness. Tyler had chosen the
art for it on December 8, 2026: a
stained-glass cardinal on a
blossoming branch over rolling
hills, a little stone church in
the valley, the sun rising behind
the glass — "That's perfect," he
said. This stone lays it.

The art rides the disc as a
seventh file, DESKPIC.BIN, made
by tools/make-deskpic.py from the
approved picture: the mark CNDP,
a palette of 256 colors reckoned
by median cut, and the picture's
512 by 384 pixels kept as runs of
palette numbers — 258,718 bytes
as it stands, against the disc's
room. It rides as a sixth module,
named in the module table's sixth
entry at both doors; the system
lifts it in its first breath like
the rest (its head spells no
feather's card, so the feather
loop passes it by and its own
pass claims it), unpacks it at
the rising into a block of
palette and numbers, and the
ground painter — one floor beside
pixfill, composing the palette
for the granted screen as it
walks — lays it over the whole
ground at the rising, each screen
pixel taking the kept pixel its
place maps to, and lays it again
wherever a window's washing
repaints the ground. Where no
picture stands, the ground is the
plain black it has always been:
the painter's other hand is
pixfill itself.

The carrying was its own work.
The picture is a quarter of a
megabyte and the low megabyte is
full — the system's stage ending
at the wall, the modules' stages
below it, no span free to hold
it. And this stone's own growth
crossed the wall Stone 81 had
left standing: the picture's lift
and painter carried the system's
loadable end a thousand bytes
past 0xA0000's line, and the
build's check refused the disc,
loudly, as it was built to do.
So the doorman walks the road
Stone 43 foresaw and Stone 81
named as the only road onward:
the firmware's own block move,
int 15h AH=87. The system is
staged in windows of 32 KiB now —
its head read and its loadable
end reckoned exactly as Stone 81
taught, then window after window
read and carried up to the
system's high home at 0x400000,
from which the protected-mode
laying reads its segments; the
picture is staged in windows the
same way, to its home at
0x340000, after the picture-
screen asking has had the
system's head (read once more
for the asking, four sectors,
cheap against the whole). The
low stage holds one window and
nothing more; the wall is down;
neither the system nor the
picture ever stands staged whole
in low memory again. The EFI
door, which loads its files
whole, claims the picture's span
at the same home and names it in
the same sixth entry. The build's
stage check holds the new law in
the old span's place: the window
against the stages and the stack,
and the loadable end, carried
up, within the block move's
24-bit reach. A machine whose
firmware refuses the move is
told so in plain words — "the
system could not be laid in this
machine's memory" — and the boot
stops there, honest.

The proof (prove-stone84) boots
the shipped disc and decodes the
picture file itself, holding the
screen against it: the ground at
the rising is the picture, sample
for sample (909 of 909 above the
windows, 418 of 432 at the
screen's right edge), the bar
stands blue at the foot over it,
and when the welcome window is
dragged down, the ground it stood
on is the picture again — 867 of
867 samples in the vacated band —
the wash laying the picture, not
a plain fill. One older proof was
re-aimed at the ground's new
face, honestly: Stone 22's
remnants reckoning and its close
sample now hold the vacated
ground against the picture's own
colors, where they held it
against black. (Stone 34's two
"stands plain" samples were
examined for the same re-aiming
and left as they stand: a probe
showed they read window bodies —
the feather's dark panel and the
terminal's dark body, covering
the old place there — not the
ground, so the picture never
stood in them.) The doorman's
proofs (Stones 81, 82, 17), both
doors (prove-nowitness,
prove-efi), and the pointer's
trail all pass on the new build.

Bench-proved only, as every stone:
Tyler's witness in UTM is still to
come.

### Stone 86 — The Doorstep Kept Clear

Tyler's first witness of the whole
house (December 14, 2026, in UTM on
his Mac) found it almost a full
desktop, with glitches: blank cream
slates standing where windows'
contents should be, Paint glitching
when used, the calculator's numbers
vanishing at a click, and a drag
leaving cream and noise across the
picture. Every one of them was the
same wound, and the bench had never
seen it, because the bench boots its
proofs with no network card in the
machine.

The feathers' doorstep — the half
megabyte at 0x200000 where every
guest is laid, wiped clean at every
visit — stands in the low memory
the heap grows up through, and the
heap is a bump allocator that never
looks back: it hands out memory
from the system's own end upward,
slice after slice, and knows
nothing of the doorstep's
reservation. On the bench's barest
shape the rising's allocations
happen to stop short of the
doorstep. On a machine that
allocates a little more at the
rising — Tyler's UTM carries a
network card, and the card's
keeping is enough — the heap
crosses into the doorstep, and the
system's own blocks come to stand
inside the guests' floor: the
desktop picture's kept pixels, and
the feathers' three cell blocks —
the feather window's canvas,
Paint's canvas, the calculator's
cells. From then on, every visit
wipes the system's own keeping.
placefeather's half-megabyte
clearing zeroes the picture's
numbers, so ground repainted from
it stands the palette's first
color — a cream, the blank slates
and the drag's leavings — and the
guest's own image, laid over the
picture's numbers, is the noise
band. Paint's every press wiped
its canvas and laid one cell back:
the strokes vanished as they were
made. The calculator's press wiped
its keys and its keeping together,
so the feather reckoned each press
from nothing — 7, then Add reading
a wiped keeping and answering
"0 add" — and the window repainted
from the wiped cells showed the
sum's line alone over black. The
bench read the calculator's block
out of a running machine and saw
it plainly: at 0x22EC50, inside
the doorstep, its key rows zeroed
by a single press.

The stone is one leap, taken in
the first breath before anything
else is allocated: a nothing
block's address is the heap's own
foot, and from it one sacrificial
block is allocated clear past the
doorstep's top (0x280000), so no
block the system keeps can ever
stand where a guest is laid. The
block is never read; the
doorstep's half of it is wiped at
every visit like the rest of the
guests' floor, and nothing cares.
The doorstep is the guests' again,
whole, as Stone 13 laid it — and
on the mended build the
calculator's block stands at
0x325C50, clear of the doorstep,
its keys and its keeping whole
across presses.

The proof (prove-stone86) is the
first that boots its machine WITH
a network card standing in it —
the shape under test — and walks
Tyler's session: the calculator
reckons 7 add 5 is 12 across four
presses and its keys still stand
after them; Paint's first red cell
still stands when the second is
laid; and the ground a drag of the
welcome window vacates is the
picture itself, sample for sample
— 867 of 867, where before the
stone it stood 23 of 867 and the
Add press had answered "0 add".
The calculator's own proof, the
picture's, Paint's, the feather
window's, and the feather door's
all pass on the new build, in the
bench's barest shape as before.

Bench-proved: Tyler's re-witness
in UTM is still to come — the
glitches of December 14 stand
answered here, and his machine is
the judge.


### Stone 87 — The Keys Belong to the Desktop

Tyler's third word from the witness was about the
keys: "can you make it so when you click the screen
and type it doesnt go to terminal?" Until now the
typing line stood open to every keystroke wherever
the user stood — the face's prompt at the screen's
foot took letters while a window was being painted
in, dragged, or read, and Stone 38 even raised the
terminal window itself whenever a letter was typed
with another window forward, as if typing were
always meant for the words. The words are the
desktop's first language, but they are the
TERMINAL's line, and a user who has clicked the
desktop and started typing is not speaking to a
window that happens to be listening behind
everything else.

The stone gives the keys a keeping of their own —
one standing, `keyfocus`, in the main body's
keeping: 10 while the keys stand with the terminal,
0 while they stand with the desktop itself. The one
gesture that takes the keys away is a press on the
bare ground: the press chain's long-standing end,
which already reckoned whether any window, panel,
menu, icon, or button had claimed the press, now
also keeps the focus — a claimed press leaves the
keys where they were, and an unclaimed one, a press
on the ground itself, gives them to the desktop.
Working in a window does not take the keys:
painting a stroke, pressing a calculator's key,
picking a note, dragging a window by its bar — the
words keep working behind the windows, exactly as
they always have, and every older proof that paints
or drags and then speaks a word stands unchanged.
The keys come home two ways: a press that ends with
the terminal forward (a press on the terminal
itself, which chooses it), and Escape — the
desktop's back-out key now also brings the keys
home at its branch's head, so after any closing or
putting-away the words are the user's again, the
covenant the editor's and files' proofs have always
walked (close a window, speak the next word) kept
whole.

The gates themselves are three, and narrow. In the
letter road's last reach, a letter joins the line
only while the keys stand with the terminal; the
old Stone 38 block that raised the terminal on a
letter is gone, its errand ended — the diversions
above it (the face feather's gift of letters while
it stands forward, the naming of a copy or a note,
the editor's draft) are not gated at all, for each
already stands behind its own forward gate, and a
window's own typing was never the complaint.
Backspace in its typing-line branch is gated the
same way; the editor's and the naming's own erasing
stands untouched. And Enter: where a line's Enter
would be consumed with the keys away from the
terminal and no window's own Enter standing open
(no draft being kept, no naming being answered, no
asking waiting), the line is held whole — not
cleared, not drawn away, its kind read as nothing —
so a word typed to the desktop waits in the line,
unanswered, until the keys come home and Enter is
pressed again; the windows' own Enters, which have
always run on an empty line, are untouched, for an
empty line's kind was always nothing. Nothing else
changed: arrows, Tab, the windows' own key ways,
and the text mode's line all stand exactly as they
stood.

The proof (`prove-stone87.sh`, one boot) walks the
whole keeping in the standard shape. At the rising
the keys stand with the terminal, and 'usb' is
answered in it. A press on the bare ground at the
desktop's right, then 'calculator' typed and
Entered: nothing opens, and the terminal's keeping
gains nothing — under the old road the calculator
stood open by then, and the ground-typed word stood
in the line besides. The terminal's body is pressed
(the choosing press), 'calculator' is typed again,
and the calculator opens: the words work when the
terminal is genuinely in use. Its 7 key still
reckons; then the ground is pressed again with the
window open, 'usb' is typed and Entered, and once
Escape has closed the calculator and revealed the
terminal, its keeping holds the one answer from the
rising alone. Last, 'usb' typed again with no click
at all is answered again: Escape brought the keys
home. On the Stone 86 tree the proof fails three of
its checks (the ground-typed word opens the
calculator, the ground-typed word stands in the
terminal, and 'usb' typed after the ground press is
answered); on this tree it passes whole. Spot
checks across the typing and pointer family pass:
the setup gate (Stone 8), the text roads (12), the
files window (19), the editor (21), dragging (22,
54), the askings (27), the calculator and Paint
kept whole (30, 86), the windows' walk (34), the
naming (40), the feathers (47, 49, 50, featherpaint,
featherstart, mend49, pointertrail), and the
terminal's own proof (38) — whose fourth boot was
re-aimed at this stone's covenant, as Stone 84
re-aimed the drag samples before it: where it once
proved that typing raises a closed terminal, it now
proves that typing leaves the closed terminal
closed, that the word typed is answered in its
keeping all the same, and that the word 'terminal'
summons the window with the keeping whole. (Stone
14's proof fails two closing checks on this bench —
the feather window's Escape closing and the welcome
window's close mark — and it fails the same two,
unchanged, on the Stone 86 tree: the failure stands
before this stone and outside its roads, and is
recorded here so it is not mistaken for this
stone's doing.) The bench cannot sit where Tyler
sat — his own witness, that clicking the desktop
and typing now leaves the terminal alone until he
chooses it or presses Escape, is the stone's true
closing proof, and it is his to give.


### Stone 88 — The USB Road Walks Every Controller

Tyler's last word from the witness was the `usb`
word's answer — "No USB keyboard is plugged in." —
with UTM's USB keyboard enabled and his keystrokes
plainly arriving (they arrived, as UTM's own
keeping says they do for compatible guests, over
the PS/2 road, which UTM always adds; the question
was never his typing but the USB roads' sight).
The bench took the question apart by wiring, and
found two truths under it.

The first was Cardnull's own fault, and it is the
stone. The UHCI road's finding (`pcifinduhci` in
usbkey.nifla) took the FIRST controller on the bus
that answered, and `usbinit` raised that one alone
and scanned its two root ports. A machine that
carries more than one UHCI — and the standard
USB 2.0 stack carries three, the companions of an
EHCI — keeps its keyboard on whichever controller
it stands on, and a keyboard on the second or
third was never seen: the word answered "not
plugged in" over a keyboard standing in plain
sight. The finding is now a reckoning —
`pcifinduhciN(skip)` walks the same bus and takes
the (skip + 1)-th UHCI that answers, passing the
earlier ones by without waking them — and
`usbinit` makes its whole walk (the schedule
built, both resets, the ports asked in turn) on
each controller in order until a keyboard stands
ready. A controller that wakes no keyboard is
stopped again before the walk moves on; the desk
is left holding the ready controller's own keeping
exactly as the single-controller walk left it, and
when no controller carries a keyboard the road
comes home quiet exactly as before. The modern
road (Stone 32's xHCI) needed nothing: on the
bench's q35 shape — UTM's own machine — it finds
UTM's USB 3.0 keyboard whole, keys and all.

The second truth is a presentation Cardnull cannot
honestly see, and the stone does not pretend
otherwise. In the USB 2.0 wiring itself (an EHCI
with its three companions), the emulator's own
ledger (`info usb`) shows its keyboard standing on
the EHCI at high speed — 480 Mb/s — handed to no
companion at all. Cardnull speaks UHCI and xHCI;
it has no EHCI road, and a high-speed keyboard on
an EHCI is simply not on any road it walks, so for
that wiring the word's answer was the plain truth.
(A real keyboard passed through to the guest
stands at its own low or full speed and IS handed
to a companion — and there the stone's walk now
finds it, on whichever companion it stands.) If
Tyler wants the emulated USB 2.0 keyboard seen,
the honest roads are UTM's USB 3.0 setting, which
the modern road already reads, or a whole new
EHCI road of its own, which is a stone for another
day and his to call for.

The proof (`prove-stone88.sh`, four boots) holds
both truths. Boots 1 and 2 stand a keyboard on the
SECOND controller — two PIIX3 UHCIs, then two
standalone ICH9 UHCIs on the q35 shape — and the
word `usb` is typed over the USB road itself (the
emulator gives its keystrokes to the USB keyboard
when one stands, so the word can only be typed at
all if the road found it): the answer names it
ready and tells the keys it has brought. On the
Stone 87 tree both boots fail — the keys never
land — and on this tree they pass. Boot 3 wires
the EHCI companion stack and reads the emulator's
ledger instead: the keyboard at 480 Mb/s on the
EHCI, the evidence for the second truth; it passes
before and after, as evidence should. Boot 4, no
USB at all, keeps the old answer whole. Spot
checks pass: the single-controller UHCI road
unchanged (Stone 6), the modern road (Stone 32),
the keys' new keeping (Stone 87), and the
calculator and Paint standing whole (Stone 30).
Tyler's own re-witness — the
`usb` word in UTM, under whichever USB setting his
machine carries — is the stone's closing proof,
and it is his to give.


### Stone 85 — The First Browser

(A note on the numbering, honestly kept: this
stone was begun before Stones 86, 87, and 88 —
the witness repairs Tyler's UTM evening called
for — and it lands after them, because those
repairs were his first word for the day. The
number stands as it was set when the work began;
the stones land in the order they were finished,
not the order they were numbered.)

The fifth feather is a browser. Chirpy is its
name — the word `chirpy` summons it into the
feather window it shares with its sisters, behind
the same door and the same whole reckoning
(checksum, seal, and signature, on every visit) —
and it is the seventh module the doorman lifts
from the disc, told apart from the welcome
feather by the name on its card (featherdoor's
`chirpymark`), as the face is told from the paint.
Its face is the sisters' panel, white on green:
its name, its invitation, an address line, and
"No page fetched yet."

The keeper types a page's name — the letters are
carried to the feather as visits, gift 2000 and
the letter's byte, over the same diversion the
face feather's letters travel, the two standings
(`faceactive`, `chirpyactive`) never set at once,
for each feather's opening clears the other's —
and presses Enter, the fetch key, which the host
claims for the feather while its face stands
forward on an empty line, as it claims the face
feather's errand key. The fetch visit is gift
4000, and the answer comes back as one more visit
through the same door: 4001 the page, 4002 the
empty watch, 4003 no card in the machine.

Chirpy owns no wire — the compiler refuses machine
tools in a guest build, as it refused them for the
face — so the host is its courier, exactly as the
host couriers the face feather's question. The
asked name is read from the feather's own keeping
in the shared cells, laid into the card road's
keeping (netcard's desk, the bytes at 49088 and
the length at field 112), and `netfetchgo` walks
`netexchange` from the fetcher's end: the page-ask
carriage broadcast — its words the mark "page:"
and the name — and the page watched for within the
carriage's own bound. Under `attend`, the watch
that Stones 77 and 80 built learned the third kind
beside the greeting and the question
(`netpollgreet`'s kinds' place, `netmatchpageask`):
a page asked for by name is answered by
`netsendpage` with the page itself from the
attending machine's shelf — "PAGE:", the name, a
newline, and the page's three lines. The shelf is
the card road's own keeping, honestly small:
'welcome', 'cardinal', and 'help', whose page
names the shelf's pages; a name the shelf does not
hold is answered with the not-held page, which
says so and points at 'help'. The page that comes
home is laid into the shared cells' unshown rows
before the answer visit — its length in row 1, its
bytes from row 2 — and the feather paints it: the
heading "Page: " and the name on row 16, its three
lines on rows 17 to 19. The fetch's tellings stand
on both machines, as the greeting's and the
question's do: the fetcher's feather shows the
page or the empty watch ("No neighbour answered."
— "The shelf may be unattended."), and the
attender's terminal tells "A neighbour asked this
machine for a page." and "This machine sent the
page it asked for."

The proof (`prove-stone85.sh`, four boots) walks
the whole road on the socket wire. Boot 1: B
attends; A opens Chirpy, types 'welcome', and
presses the fetch key — A's window heads the
fetched page with its name and shows its three
lines, and B's terminal tells both attend
tellings. Boot 2: B never attends, and A's window
tells the empty watch. Boot 3: no card fitted, and
the window tells the system's own no-card words,
the address standing beneath them. Boot 4: A asks
for 'zzz', and the not-held page stands in A's
window under the asked name. (The stone's
completion found the partial work's one fault in
the proof itself, not the system: its address
reads were aimed at the panel's row 19 where the
feather paints the address on row 18 — a miss
that also burned the attender's bounded watch in
bench time before the fetch key was pressed. The
reads stand at the feather's own rows now, and
the four boots pass whole.) On the Stone 87 tree
— the bench as it stood when this stone was set
aside — the proof fails nine of boot 1's checks:
there is no Chirpy on that disc, and no page
comes home. Spot checks pass: the greeting road
the page kind stands beside (Stone 77), the face
feather's errand over the same exchange
(featherstart), the feather door's family
(featherpaint), the doorstep kept clear under the
new module's lift (Stone 86), and the calculator
and Paint standing whole (Stone 30). With this stone the house stands
whole — Milestone 1's building is done; what
remains of it is Tyler's own UTM witnesses, which
are his to give.

### Stone 89 — The Far Shelf Asked by Number

Milestone 2 — Chirpy Learns to Wander — begins.
Stone 85's browser could fetch only from a
neighbour: the page-ask was broadcast to every
machine on the wire, and only an attending
Cardnull machine's shelf answered. But a real
page server is not a neighbour running this
system — it is a program that keeps one number
and answers asks addressed to it. This stone
builds the addressed asking, the transport
piece the wandering stands on.

When the neighbour's watch ends empty, the host
now asks a second time, by number
(`netfarfetchgo`, in the wire's card module):
the wire's address-asking (Stone 68's road)
first learns the card address of the road's
near end, 10.0.2.2 — the number every road here
already treats as the wire's other end (the
'net' word asks it; the first carriage was
addressed to it) — and the page-ask is then
laid to that address and that number alone, in
a new shape of the page carriage
(`netsendpage`, which == 2) wearing the ask's
own words. The answer is watched for by the
page watch itself, and a page that comes home
by this road is laid into the feather's cells
and carried to the window exactly as a
neighbour's page is — the feather neither
knows nor needs to know which road brought it.

Proven by `prove-stone89.sh`. The wire's other
end is a bench program that is not this system
(`proofs/stone89-server.py`): a page server at
10.0.2.2 keeping a page, 'river', that stands on
no Cardnull shelf. Boot 1: the keeper asks
Chirpy for 'river'; the server's own log —
reckoned by the proof — tells the broadcast ask
heard and NOT answered, the address-asking
answered, the addressed ask answered with the
page, and the feather window shows the page,
its name on the heading row and its three lines
beneath. Boot 2: the server hears everything
and answers nothing, and the window tells the
empty watch in the same words as ever. On the
Stone 85 tree the proof fails boot 1 in four
checks: the fetch ends at the empty telling, for
there is no far road. Spot checks pass: the
neighbour's road whole (Stone 85, all four
boots), the address-asking (Stone 68), the
first carriage (Stone 69), and the hearing law
the fetch still speaks only under (Stone 70).

Honest limits: the near end is addressed by its
number, not by a name — name-resolution is a
road of its own, and page names already travel
inside the ask and are resolved by the server
that keeps them, so this stone does not fake
the layer. The page a far server sends is
bounded as every page here is (the page keeping
holds 1024 bytes), and it is read as three
lines, as Stone 85 left the reading — the
plainer reading is the next stone. And the
bench's own honesty: on the keeper's machine
the same addressed ask rides the emulator's
user network, whose own address-answering for
10.0.2.2 the bench confirmed by the 'net' word
(it answers from its own card address, as the
wire's address-asking expects); but this bench
cannot itself hold a UDP conversation with a
server on its host — the bench's sandbox
refuses its own processes' outbound UDP
sendings — so the far road is proven here on
the stream wire, against a server program
standing at the near end's number and address,
which is the road's own shape in either
dressing.

### Stone 90 — The Page Read Plainly

Stone 85's browser painted a page as it
arrived: its first three lines, raw, clipped at
the panel's edge — a page with more to say was
cut off mid-word, and a page wearing marks wore
them in the window. This stone teaches Chirpy
the plain reading.

The feather now walks the fetched page's text
as display lines (`pagewalk` in the feather):
the text's own lines are wrapped at the
window's width, forty-nine letters, breaking at
the last space the width holds (a word longer
than the width is broken at the width itself);
a line beginning "# " stands as a heading — the
mark is not painted, and its words stand in
yellow on the green; an empty line of the text
stands as one empty display line. The window
still holds three lines at a time, and while
more of the page stands below, "(more)" stands
at the heading row's end in the heading color.
While a page stands shown, Space is the
reading key: each press passes the window three
display lines further, and the last pass slides
the window to the page's end and no further —
the reading standing is kept in the feather's
keeping (row 0, columns 18 and 19) and laid
fresh with every page that comes home. A page
of three plain lines or fewer — every page the
neighbour's shelf keeps — reads exactly as it
did before this stone: the same words on the
same rows in the same color, and no "(more)".

Proven by `prove-stone90.sh`, against the far
server's marked 'river': a heading line, a line
of seventy-nine letters, and four more lines —
seven display lines in all. Boot 1: the heading
stands without its mark and in the heading
color (decoded against the palette's own
yellow); the long line stands wrapped — "...to
the mill" ending the second row, "pond, and
turns the great wheel." the third; "(more)"
stands. Boot 2: Space reads on to the fourth,
fifth, and sixth lines with "(more)" still
standing; Space again slides the window to the
page's end — fifth, sixth, seventh lines,
"(more)" gone — and a third Space changes
nothing. On the Stone 89 tree the proof fails
boot 1 in three checks: the page stands raw,
its heading wearing its mark in white, its
second line where the wrapped remainder
belongs, and no "(more)". Spot checks pass: the
far road whole (Stone 89), and the neighbour's
pages rendering exactly as before (Stone 85,
all four boots).

Honest limits: the marks are two, and only
two — the heading "# " and the newline. There
is no emphasis, no list, no picture; a page is
words. The reading passes forward only — there
is no reading back but fetching the page anew.
And links are not yet followed: a page may
name another page, but Chirpy cannot yet walk
to it. That is the next stone.

### Stone 91 — Links Followed

A page could name another page — [mill] in its
text — but the name just stood there, painted
as raw brackets, and the keeper who wanted the
mill page typed its name letter by letter.
This stone teaches the wandering its last
step: the links are followed.

One link rule stands on both sides of the
wire, kept identically: in a page's text, a
'[', then one to sixteen small letters, then a
']' is a link to the page of that name; links
are numbered in the order they stand in the
text, one to nine — a bracketed name beyond
the ninth, and any bracket that does not match
the rule, is plain text. In the window
(pagewalk, in the feather) a link is an atom
of the reading's flow: never split across
display lines, reckoned in the wrapping at its
painted width, and painted in the link color,
cyan on the green — its name's letters, then
its badge, "[1]". The following itself is the
host's carrying, as the fetching has always
been: the feather cannot signal the host (the
door's road gives its give-value no hearing),
but the host holds the fetched page itself, in
the wire desk's keeping — so while a page
stands shown (the host's own standing,
`chirpypage`, set when a page is carried home
and cleared when the telling is empty, when
Chirpy is opened afresh, and when a key begins
a new name), a digit key is heard against the
held page (`netlinkfind`): the digit's link is
found, its name is laid into the feather's
keeping in the shared cells, and the fetch
visit is asked — the whole fetch road, the
neighbour's shelf first and the far shelf by
number after, then runs exactly as the Enter
key's asking runs it. A digit whose link does
not stand, and every other key but Space (the
reading key), falls through to the feather as
a letter of a new name, exactly as before.
The links are numbered by the whole page, not
by the window's slice of it: a link below the
fold follows as surely as one in sight.

Proven by `prove-stone91.sh`, against the far
server's three linked pages. Boot 1: 'river'
stands with "mill[1]" painted in the link
color in its line's flow, the words around it
in the page's white — and the digit 1 fetches
the mill page into the window. Boot 2: the
digit 2, pressed from the page's first window
though the [ford] link stands below it under a
standing "(more)", fetches the ford page.
Boot 3: from 'mill', its own first link —
"Back to the [river] you go." — is followed,
and the river page stands again. On the Stone
90 tree the proof fails boot 1 in five checks:
the link stands raw in white, and the digit
begins a new name ("Page: 1") in the address
line. Spot checks pass: the plain reading
whole (Stone 90), the far road (Stone 89), the
neighbour's pages (Stone 85), and the keys'
keeping the digit now shares (Stones 87 and
38).

Honest limits: there is no going back but
fetching again — the wandering keeps no path
behind it; a keeper who wants the river page
from the mill follows the mill's own link, or
types the name. The links a keeper can press
are nine, as the numbering is nine. And the
pages themselves are still the page road's
pages: a name, a heading, and words — small,
plain, and whole. With this stone the
milestone's arc stands complete: Chirpy
fetches a real page over the wire, from a
server that is no neighbour of ours; reads it
plainly, headings, wrapping, and reading on;
and follows its links from page to page.

### Stone 92 — The Watch Wakes in the House

Milestone 3, the Preemption Road, opens here.
The language beneath this house has grown a
watch: a host may make a body function named
`tickwatch`, and the runtime's timer stub calls
it on every knock — a hundred a second — with
every register preserved and the call-guard
count set aside. The watch runs in interrupt
context, in the middle of whatever the house
was doing, so it must be short, never wait, and
never allocate. This stone adopts the watch in
the house, and spends it on one plain reckoning:
how long a feather's visit stood open, in
knocks.

The reckoning rides on two spare cells of the
guest desk that no word used before, at +48 and
+56 — the pattern the language gate's takeback
host proved. Just before each of the house's
five `runfeather` receivings (the welcome
feather, paint, calculator, face, and Chirpy),
`markvisit` lays the present knock on the +48
cell and clears +56. On every knock while a
visit stands open (the runtime's `__door_open`
flag), the watch lays the span so far — the
present knock less the mark — onto +56
(`visitspan` reads it back). The watch asks
for no taking-back in this stone; it only
reckons.

The watch's reckoning is a floor block that
takes NO inputs, and that is load-bearing, not
style: a floor block's number inputs are
written into the shared `__floor_inputs`
keeping before the call, and the watch runs on
the knock inside whatever the house was doing
— including inside the house's own floor
blocks, whose keeping a handed input would
overwrite. A zero-input block writes none of
that keeping, and the timer stub preserves
every register, so the watch leaves the
interrupted code exactly as it found it. The
block reads the knock count itself, from
`[__ticks]` — the same count the stub handed
over as the watch's `tick`, which therefore
stands unused in the body by design — and it
writes only the desk's +56 cell, and only
while a visit stands open. (The shipped
welcome feather's `paintbase` already proved
the zero-input floor's shape in this house.)

The telling: at the welcome visit only, when
the visit stands, the answer now carries the
span in both faces — "The feather visited, and
has gone home again. The visit ran N knocks."
— the first sentence word for word as it
always stood, the span as its own sentence,
composed the house's way from `visitspan()`.

Proven by `prove-stone92.sh`: a slow feather
(`proofs/stone92-slow-feather.nifla` — the
welcome feather's exact shape, its lines
saying it is slow, and a dependent-add burn in
a floor block between painting and going home)
is built, sealed, and signed as the shipped
feathers are, and laid on a variant disc in
the welcome module's place. Booted at the BIOS
door, the visit stands — its own painted lines
decoded in the feather window — and the
answer's span stands within the band of 40 to
900 knocks: the proof read 94. The burn's
calibration stands in the fixture's own
header: a first burn of 40,000,000 iterations
read back as 11 knocks, so the count stands at
400,000,000.

Fail-before, recorded honestly, in two shapes.
Against the pre-tickwatch compiler — a scratch
worktree of the Nifla repo at its HEAD, Stone
72, its `niflac` built there, the OS built
with it by `NIFLA_REPO` — the build itself
fails: the linker names `__door_open`
undefined, for the old runtime has no door flag
for the watch to read; the proof fails before
any boot. And at scenario level, on the Stone
91 tree with this stone's proof laid over it,
the same disc boots and the same slow visit
stands and goes home — but the answer carries
no span sentence at all, and the proof fails
on the span check alone. The scratch worktrees
were removed when the runs were done; the
Nifla repo itself was never modified. Spot
checks pass whole: the feather's startup
reading (prove-featherstart), the desktop
(Stone 38), the neighbour's road (Stone 77),
the first browser (Stone 85), and links
followed (Stone 91).

Honest limits: the watch reckons and tells;
it does not yet act — no visit is taken back
in this stone, however long it stands. The
span is told only at the welcome visit,
though every receiving is marked and
reckoned. And the compiler beneath this stone
also carries, riding along unclaimed here,
the context door — `callguest` running a
guest on its own stack, the door's keeping,
and `takeback()` to ask for a guest to be
taken back — whose own stone is next.

### Stone 93 — The Door Stands in the House

Milestone 3, the Preemption Road, continues.
Beneath Stone 92's watch, the compiler already
carried Stone 63's second slice — the context
door — and this stone adopts it in the house.
Adoption here means no change to `src/` at all:
the house's `runfeather` has called `callguest`
since the door's first shape, and what the
compiler now writes under that call is the
door. The stone is the proof that the house
stands on it, and the census that nothing else
moved. (House precedent: Stones 63 and 83 were
census and proof stones in the same way.)

The door, plainly. Before the guest is called,
the host's context is laid by in the door's
keeping: the callee-saved registers (rbx, rbp,
r12–r15) in `__door_frame`, the host's stack
pointer in `__door_host_rsp`, and this call
site's own continuation in
`__door_land_target` — all of it laid before
the open flag is set, so in the small windows
at the door's edges a taking-back knock still
lands on a whole, valid context. The ask is
cleared, the door is opened, and the stack is
switched to the guest's own stack — 64KB of
the host's BSS, its top at `__guest_stack_top`
— and the guest is called there, on a stack of
its own. The guest's own return lands on the
line after the call, still on the guest stack;
the host's stack and frame are restored inline
there, and both roads — the plain return, and
a taking-back landing at the saved
continuation — meet at the continuation, which
closes the door and takes the cursor back. A
guest may now spend stack the host never had:
the host's whole stack is 16KB, and it is no
longer the guest's ceiling.

Proven by `prove-stone93.sh`: a deep feather
(`proofs/stone93-deep-feather.nifla` — the
welcome feather's shape, gift in, paint, give
back) whose visit dives before it paints.
`dive(n)` calls itself down to `dive(0)` and
gives back n, one plus the dive below it, and
every frame is fat: eight number locals, each
genuinely spent in the frame's reckoning (each
feeds the next in a chain that walks out to
n + 100 and back, and the chain's last link is
added into the frame's giving). The compiler's
own assembly for dive reads `sub rsp, 80` —
with the saved frame pointer and the return
address, 96 bytes a call. The visit calls
dive(450): 450 nested calls stand under the
guest's own 500-deep call guard, and some 43KB
of stack stands at the dive's bottom — more
than two and a half times the host's whole
stack, well inside the door's 64KB. After the
dive returns, the feather paints its lines,
one carrying the reckoning as composed text —
"I dove 450 deep, and came back whole." — the
painted number being the dive's true result,
so a corrupted run would paint a wrong number
or no line at all. Booted at the BIOS door,
the proof reads the painted reckoning true,
and the terminal's answer whole — "The
feather visited, and has gone home again. The
visit ran N knocks." — N read as 0 on both
visits: for all its depth the dive is quicker
than one knock, and the watch's sentence
stands whole with it. Then the same visit is
run a second time and checked again, whole:
the door and its stack are reset cleanly
between visits, and nothing the dive touched
stayed broken.

Fail-before, executed, not supposed. A scratch
worktree of this repo at Stone 91 (`53a4e74`),
with this stone's proof laid over it, was
built with a scratch worktree of the Nifla
repo at its HEAD (`2ec1d13`, Stone 72 — no
watch, no door: there `callguest` calls the
guest on the host's own stack), its `niflac`
built in the worktree and passed by
`NIFLA_REPO`. The disc built and booted; the
desktop stood; the machine's ears opened and
answered 'time'. At 'feather' the visit began
— and the green panel never stood, through
the proof's whole sixty-second wait, and no
answer ever came: the proof fails on the
visit's first check. A diagnostic boot of the
same disc, watched by hand, gives the shape
precisely: the machine did not reset — the
screen stood at 1024x768 throughout, never
falling back to the BIOS text mode — and it
did not freeze solid either: the screen's
pixel counts kept shifting by tens from
sample to sample, the desktop clock's
repainting still going on the knocks. But a
second 'time', typed twenty-four seconds
after the visit began, stood unanswered when
the screen was read three seconds on — the
only 'The time is' in the terminal's keeping
is still the first knock's. The dive ate the
host's 16KB stack and marched down through
the keepings below it, and the house is left
standing on its feet and deaf: the face still
paints, and the visit never comes home, and
nothing is answered again. Both scratch
worktrees were removed when the runs were
done; both repos stand exactly as they were
found, and the Nifla repo itself was never
modified.

The census, run whole and sequentially on
this tree with the current compiler, passes
whole: the feather's startup reading
(prove-featherstart), the feather's painting
(prove-featherpaint), the desktop (Stone 38),
the neighbour's road (Stone 77), the first
browser (Stone 85), Chirpy kept between
visits (Stone 86), the page fetched whole
(Stone 87), the fetch's honest edges (Stone
88 — passing after two wedged boots, which
are no verdicts, were relaunched), the far
shelf asked by number (Stone 89), the page
read plainly (Stone 90), links followed
(Stone 91), and the watch in the house (Stone
92). No check failed anywhere in the census.

Honest limits: the door gives a hung feather
a stack of its own, and the host a way back —
but only the first half of that stands here.
The landing point is saved and the plain
return is proven; the taking-back itself,
landing a hung visit on the saved context, is
Stone 94's work, and no visit is taken back
in this stone. And the door is a stack and a
saved context, not a wall: host and feather
still share one privilege level and one
memory, and a faulting feather still stops
the whole machine.

### Stone 94 — The House Takes Back a Spinning Feather

Milestone 3, the Preemption Road, is
completed here: hook, door, eviction — the
three slices Stone 63 mapped. Stone 92 gave
the house the timer's watch, which reckons a
visit's span into the guest desk's +56 cell on
every knock. Stone 93 adopted the context
door beneath `callguest`. The compiler has
also carried `takeback()` — a host word that,
called from the watch, asks for the guest now
inside to be taken back at that very knock:
the timer stub spends the ask by rewriting
the interrupted frame's saved return to the
door's landing, and `callguest` gives back
whatever the guest last gave (0 for one that
gave nothing). The language gate
(`run-bare-takeback.sh`) proved the mechanism;
this stone spends it as house policy.

The policy stands in `tickwatch`, in the
gate's proven shape: the watch's floor block
keeps its zero-input discipline and its
span-writing exactly, and after the span is
reckoned and stored at +56, the block's gift
is 1 (due) when the span stands over 500
knocks, else 0; after the block, `if due == 1
{ let asked = takeback() }`. The budget is
five seconds, and its reckoning stands in the
watch's own header: every honest visit in
this house is a reckoning of milliseconds —
Stone 93's 450-deep dive read 0 knocks, and
Stone 92's deliberately slow feather (400
million dependent adds) read 94 — so five
seconds stands roughly fifty times beyond
the slowest honest visit ever measured here.
And no honest visit ever waits on the world:
the waiting (the network's, in Chirpy's case)
is the host's work, done between visits,
never the feather's. A feather still inside
at 500 knocks is not working; it is hung, and
the house takes it back.

The door's sixth answer. Immediately after
each of the five `runfeather` receivings
(welcome, paint, calculator, face, Chirpy —
each already calling `markvisit()` before),
the site overrides in its own variable: `if
visitspan() > 500 { how = 6 }`. The boundary
is exact, and the comments at the welcome
receiving say why: the watch writes the span
on every knock while the door stands open,
so a feather that came home on its own leaves
a span of at most 500 standing; a span over
500 can only stand where the watch asked at
that knock and the timer took the feather
back. (Refusals never open the door:
`markvisit` cleared +56, and it stays 0.) The
door itself still gives 3 for such a visit —
it stood, and something came back — so the
span is what names it.

The reckoning: code 6 counts as a turning
away in the Shield, beside each site's
existing 2/4/5 branches, with each site's own
desk copies laid as they already are. At the
welcome receiving the telling stands in both
faces, in the house's plain voice — "The
feather stopped answering, so the house took
it back." No refusal note is sounded: it was
not refused; it was let in and then removed.
And the `how == 3` standing work does not run
for a 6 — the window's visit painting
(`pset(pixdesk, 184, 1)`) is not laid, so the
feather window keeps what stood there
before. At the paint receiving the keeping
discipline is the point: the `phow == 3`
keeping work (Stone 26's write-through of
the painted region to the keeping disk) does
NOT run for a 6 — a taken-back visit writes
nothing through; the keeping keeps the last
whole picture, and the window's cells keep
whatever the feather painted before it hung,
until the next opening visit repaints. At the
calculator, face, and Chirpy receivings the
Shield's counts are the telling, as with
refusals there today; no new words stand at
the desktop sites.

Proven by `prove-stone94.sh`: a spinner
(`proofs/stone94-spinner-feather.nifla` — the
welcome feather's shape, painting its lines
FIRST — "A spinning feather is visiting" /
"I am going round and round." — then spinning
forever in a floor block: a dependent-add
loop with an unconditional jump back, no
calls, so the call guard is never troubled,
and never a `guestgive`) is built, sealed,
and signed as the shipped feathers are, and
laid on a variant disc in the welcome
module's place. Booted at the BIOS door, the
word `feather` is typed; the spinner's
painted lines stand decoded in the feather
window; the taking-back answer stands whole
in the terminal — after 6.7 seconds of bench
time, the five seconds of knocks and the
bench's own reading of them — and the
went-home answer does not stand for the
visit; and the house stands after: `time` is
answered anew in the terminal, and, the
terminal left, the desktop's face stands, its
icon names and the bottom bar's clock. One
preparation stands in the scenario, with its
reason written at its head: the feather
window shows a feather's cells only once a
visit has stood in it (the 184 standing a
stood visit sets and a taken-back one does
not), so the shipped face feather is visited
first — its opening visit stands in the same
shared window and sets the standing — and the
spinner's lines then stand in the window to
be read, the window having kept its standing
through the taking-back.

Fail-before, executed, not supposed. A
scratch `git worktree` of this repo at Stone
93 (`fcc1c56`), with this stone's proof laid
over it, was built and booted. The desktop
stood; the machine's ears opened; the face
feather's preparation visit stood whole. Then
the spinner's visit began, and nothing ever
came back: the watch on that tree reckons the
span but holds no budget and never asks, and
the door alone takes no one back. The proof's
bounded thirty-second wait expired and it
FAILS on the answer check — the terminal's
answers still ended at the face visit's. The
feather window still showed the face
feather's own lines — the last frame the
house ever painted: the spinner had painted
the shared cells, but no repaint ever showed
them, the host never returning from the
visit. A `time` typed afterward stood
unanswered when the scenario read the screen;
the desktop's icon names and bar clock stood
readable on the frozen frame, and nothing
was answered again. The scratch worktree was
removed when the run was done; the tree here
stands exactly as it was found, and the
Nifla repo was never modified.

Spot checks pass whole, run sequentially on
this tree: the watch in the house (Stone 92),
the door in the house (Stone 93), the first
browser (Stone 85), links followed (Stone
91), the feather's startup reading
(prove-featherstart), and the desktop (Stone
38).

Honest limits, stated plainly. (i) This road
covers the HUNG feather, not the fallen: a
faulting feather still stops the whole
machine, as the door's honesty has always
said — the door is a stack and a saved
context, not a wall. (ii) A feather whose
floor blocks shut the machine's ears — a
`cli` in floor assembly — is beyond the
knock's reach: preemption reaches feathers
that leave the timer able to knock, and the
door's seal and signature are the guard over
what gets in at all. (iii) A taken-back
feather's window keeps its last painting
until the next opening visit: the taking-back
restores the house, not the picture. With
this stone, Milestone 3's road stands whole
as Stone 63 mapped it — the hook (the watch),
the door (the guest's own stack and the saved
context), and the eviction (the budget and
the taking-back, spent here as the house's
own policy).

### Stone 95 — The Seal Takes the Name Signature

Milestone 4 opens with a word, at Tyler's
standing call: the feather card's seal line is
renamed. Where Stone 66 wrote `seal:` and
Stone 74 wrote `signature:` beneath it, the
card now carries two `signature:` lines:

```
CARDNULL FEATHER 1
name: …
needs: …
bytes: …
checksum: <16 hex>
maker: Cardnull
signature: <64 hex — the maker's seal>
signature: <128 hex — the maker's true signature>
```

The two lines are told apart by their values'
lengths — sixty-four hex letters is the seal,
one hundred twenty-eight is the true
signature — and the build writes the seal
first, where the seal has always stood. The
values are unchanged, and so are their
reckonings: the seal over keyphrase ‖ maker ‖
program, the signature over maker ‖ program,
reckoned by the door in the same order as
before, checksum, seal, signature.

The door honors the old word. In `cardparse`
the `signature:` branch now reckons by length:
a 64-hex value sets the seal's place, a
128-hex value the signature's, anything else
is a damaged card; and the `seal:` branch
stands exactly as Stone 66 left it, so a card
whose seal line still reads `seal:` is
reckoned exactly as before. Its reckonings
stand because neither the seal nor the
signature covers the card word itself — both
cover the maker line's value and then the
program bytes — so changing the word moves
no reckoning, and every older card in the
world keeps the verdict it always had.

What changed: the door (`src/featherdoor.nifla`,
the `cardparse` branch and its comments);
`tools/seal-feather.py`, which writes the seal
under the new word and refuses a card already
carrying `maker`, `seal`, or `signature`;
`tools/sign-feather.py`, which finds the seal
line under either word (a `signature:` line
of exactly 64 hex is the seal; one of exactly
128 is a signature already carried) and lays
the true signature immediately after it;
`build.sh`'s comment, which names the new
word; and `prove-stone75.sh`'s fixtures,
which find their lines under the current
word: the re-sealed forgery rewrites the seal
line (the 75-long `signature:` line,
accepting `seal:` too), and the swapped
signature is laid into the 139-long
`signature:` line, not the seal's.
The historical sections above stand as
history: Stones 66, 74, and 75 wrote `seal:`
because that was the word of their day.

Proven by `prove-stone95.sh`, four boots.
Boot 1: the shipped disc as built — welcome,
paint, calculator, and face all visit under
their new-word cards, and the Shield shows
four let in, none turned away. Boot 2: the
shipped welcome feather with its seal line's
word rewritten back to `seal:`, value
untouched, on a variant disc — let in, its
panel stands, the Shield shows one let in and
none turned away: the old word reckons as
before. Boot 3: the new-word forgery — one
program byte flipped, the checksum honestly
recomputed, the seal line under its new word
left stale — refused in the seal's own plain
words, no panel, one turned away. Boot 4:
the shipped welcome feather with its seal
line dropped entirely — `bytes:` and
`checksum:` still true, for they cover the
program only — refused as a damaged card, in
the "not whole" words, no panel.

### Stone 96 — Chirpy Steps Back

Milestone 4 continues. Stone 91's honest
limits recorded the wandering's want: "there
is no going back but fetching again — the
wandering keeps no path behind it." This
stone gives Chirpy a path behind it.

The path is the host's keeping, as the
fetching and the following have always been
the host's carrying. Whenever a fetch brings
a page home — a 4001 outcome, whether the
asking was Enter's or a digit's link-follow —
the page being left is first copied whole
into the host's path-keeping: its name and
its full payload, exactly as they were laid
in the feather's keeping (the payload itself
carries the name, "PAGE:", the name, a
newline, the text, so the name is kept with
it). The copy is made into a stash before the
wire is asked, and laid on the path only when
the new page truly comes home: an empty watch
or a missing card lays nothing down, and a
page is never left on the path by a fetch
that failed. The path holds at most FOUR
pages behind the standing one; when a fifth
would be laid down, the oldest falls off the
back. Chirpy opened afresh keeps no path and
no current page: the wandering begins again
from no page.

The new key is B. While a page stands shown,
the host hears the letter B as it hears the
digits — in the same typing diversion, under
the same gate — and the feather never
receives it as a letter. While a name is
being typed no page stands in that standing,
and B stays an ordinary name letter, carried
to the feather as every letter is. On B: if
the path is empty, the host asks a new visit,
4004, and the feather paints the plain
telling "There is no page behind this one."
in the page area, in the manner of the 4002
and 4003 tellings — Chirpy's name on the
heading row, the telling under it, the
address line still naming the standing page —
leaving the standing page untouched: its
keeping, its laid payload, and its reading
standing all stand exactly as they stood, so
its links are still counted from it and can
still be followed. If the path holds a page,
the host pops the nearest page behind, lays
its name and payload into the feather's
keeping exactly as a fresh fetch homecoming
lays them — the name in the name keeping, the
length in row 1, the bytes from row 2 — and
into the wire desk's keeping too, so the page
stands whole again, and asks the 4001 visit:
the feather paints it from the top, the
reading standing reset, as on any homecoming,
and the address shows the stepped-back page's
name, as it does after any fetch. The feather
cannot tell a stepped-back page from a
fetched one, and needs no new painting for
one.

There is no forward road, stated plainly: the
page stepped away from is NOT kept. Stepping
back spends the path behind; the page that
stood in front is gone from the keeping, and
can be reached again only by fetching it
again — by name, or by a link from a page
that stands. Nothing else about fetching
changes: the neighbour is asked first and the
far shelf after (Stone 89), links are counted
from the laid page (Stone 91), and the page
is read on by Space (Stone 90).

What changed: the host (`src/cardnull.nifla`)
— the path-keeping, the stash, and the
current page's standing beside Chirpy's other
standings; the B hearing and the step-back
laying in the typing's diversion, beside the
digits' following; the stash and the laying
down in the fetch's carrying, at the 4001
outcome; and the path cleared where Chirpy's
opening visit stands — and the feather
(`src/chirpy-feather.nifla`), which learns
one visit only: 4004, the no-page-behind
telling, painted without moving the standing
page's standing cell from 3.

Proven by `prove-stone96.sh`, two boots, each
joined by the stream wire to the far page
server (`proofs/stone96-server.py`) keeping
the linked pages 'river', 'mill', and 'ford'.
Boot 1: 'river' is fetched, its first link
followed to 'mill'; B steps back and the
river page stands again whole — heading,
lines, and its first link painted as a link;
B again finds the path empty — the telling
stands in the page area, the address still
names 'river' — and the river page is still
the standing page, for its second link is
followed to 'ford'; B once more steps back to
the river page, which that following had laid
behind the ford page. Boot 2: 'river' is
fetched and B is pressed with an empty path —
the telling stands in the page area in the
fetch tellings' manner, the address still
names 'river', and the river page still
stands whole: its first link is followed
afterwards and the mill page comes home by
it.

Fail-before, executed, not supposed. A
scratch `git worktree` of this repo at Stone
95 (`ac1f13e`), with this stone's proof laid
over it, was built and booted. The river page
was fetched and its first link followed to
the mill page, exactly as on this tree — and
there the roads parted: on that tree B is
only a letter, so the stepping-back presses
began a new name in the window ("Page: b",
then "Page: bb" standing on the address
line), the mill page never left the window,
no telling ever stood, and the second link
fetched nothing. Boot 1 FAILS there with
eleven checks unmet, every one of them a
check on behavior this stone adds. The
scratch worktree was removed when the run
was done; the tree here stands as it was
found.

Spot checks pass whole, run sequentially on
this tree: links followed (Stone 91), the
page read plainly (Stone 90), the far shelf
asked by number (Stone 89), and the first
browser (Stone 85).

Honest limits, stated plainly. (i) The path
holds four pages behind, no more: a longer
wandering forgets its beginning, oldest
first, and no telling marks the falling off.
(ii) There is no forward road, as written
above: stepping back is spending, not
browsing two ways. (iii) The path is the
host's keeping in memory only: it is not
written to any disk, and a resting or a fresh
opening of Chirpy leaves it behind. (iv) B is
a reading key only while a page stands shown,
and there it always steps back or tells: a
name beginning with B can be typed only when
no page stands shown — from Chirpy's fresh
face, or after a fetch has ended in one of
its tellings.

### Stone 97 — The Calculator's Back Key

Milestone 4 continues. Stone 30's calculator
reckons chained sums from pointer presses, but
a mistyped figure could only be undone by
Clear, which restarts the whole sum. This
stone gives the calculator a Back key.

The key stands on the panel's last row, row
17, beside Clear, at columns 34 to 47 — the
workings' keys' own columns, on the one row
they leave free — painted purple like the
workings, an editing working of its own kind,
and named in plain letters: "Back". No
existing key moved: every Stone 30 key keeps
its place and its meaning, and Stone 30's
press coordinates land as true as they ever
did.

What Back undoes is one thing only: the last
figure of the number being typed. Pressed
while a number is being typed, it drops that
number's last figure — the entry's size
divided by ten, its length one less — and the
sum's line is repainted with the shortened
entry, exactly as if that figure had never
been pressed. When the dropped figure was the
entry's only figure, the entry is empty and
the display returns to the standing reckoning
as it stood before typing began — the sum and
its working, or the plain standing sum.

What Back does not do, stated plainly: it
does not un-speak a spoken sum — pressed after
Equals has answered, with nothing being
typed, it does nothing at all. It does not
clear a standing trouble: "Cannot share out
by 0." and "That sum is too big." still wait
for Clear, exactly as Stone 30 left them. And
it never touches the standing sum or a
working taken up: Back pressed before any
figure, or with only a sum and its working
standing, changes nothing. Nothing else about
the reckoning changes: the six-figure entry
cap, the result cap, chained reckoning,
division's remainder words, and sums below
nothing all stand as Stone 30 left them.

What changed: the calculator feather alone
(`src/calculator-feather.nifla`) — the Back
key painted in `paintkeys` beside Clear, the
press at row 17, columns 34 to 47 read as
Back among the press's reckonings, and the
one new reckoning it carries: while no
trouble stands and a number is being typed,
the entry divided by ten and its length one
less, the entry empty when its last figure
falls. No host change, no new keeping: the
entry and its length already lived in row 0's
cells, and Back simply reckons them down.

Proven by `prove-stone97.sh`, two boots, each
typing 'calculator' and driving the bench's
PS/2 mouse on the real pointer road, the
sum's line decoded off the feather's own
painted cells after each stage
(`proofs/stone97-boot1.py`,
`proofs/stone97-boot2.py`). Boot 1: the Back
key stands decoded on the panel — purple,
named "Back", beside Clear — with Stone 30's
keys in their places; presses 1, 2, 3 build
the entry "123"; Back drops the last figure
— "12"; Back again — "1"; a press on 5 makes
"15", as if the dropped figures had never
been pressed; Add, 5, Equals speaks the sum
the edited entry truly makes: "15 add 5 is
20". Boot 2: a press on 7 types the entry,
Back drops its only figure, and the line
stands as it stood before the 7 — "0", the
standing reckoning untouched; Back again,
with no entry being typed, changes nothing
at all, the line read again after the press
has had its full chance to speak; then 4,
Times, 6, Equals speaks "4 times 6 is 24".

Fail-before, executed, not supposed. A
scratch `git worktree` of this repo at Stone
96 (`63f8e04`), with this stone's proof laid
over it, was built and booted. The calculator
opened and reckoned exactly as on this tree —
the entry "123" built figure by figure — and
there the roads parted: on that tree the
panel spot beside Clear is bare panel, no key
stands there and its name reads as spaces,
and the presses at Back's place fell on
nothing: the entry stood at "123" through
both presses and the reckoning that followed
never spoke. Boot 1 FAILS there with eight
checks unmet, every one of them a check on
the key or the behavior this stone adds. The
scratch worktree was removed when the run
was done; the tree here stands as it was
found.

Spot checks, run sequentially on this tree:
the calculator reckoning whole (Stone 30),
the windows' standing (Stone 38), and the
feather door at startup (prove-featherstart)
— all PASS. (The featherstart run failed
once on a startup painting read — the feather
window's title and body not yet painted when
first read — and passed whole on its rerun;
the calculator is not on that road.)

### Stone 98 — The Editor Asks Before Letting Go

Milestone 4 continues. The editor window was
the roughest daily-life window in the house:
Escape or its close mark threw away an unkept
draft with no asking — Stone 21's own recorded
caveat, "a draft not yet kept is thrown away
with the window" — while deleting a kept note
has asked carefully since Stone 27. This
stone ends the silent discard.

Now, while the editor stands in its writing
way holding words that are not kept yet,
Escape and the close mark do not close the
window. The close asking stands in the window
instead, in Stone 27's asking manner: the
plain word of the standing — "These words are
not kept yet." — the draft's own words under
it, and three choices, the picked one white
on blue: "Keep it", "Let it go", and "Stay".
The asking opens with "Stay" picked, as Stone
27's asking opens with "Keep it" picked, so
Enter alone loses nothing and closes nothing.
The choices are taken by press on their rows
or by key — the arrows move the pick, Enter
does the picked choice, and Escape while the
asking stands puts it away, as "Stay" does.
"Keep it" keeps the draft through the very
notesave road Enter keeps by, and then the
window closes, as the Escape that raised the
asking meant it to. "Let it go" throws the
draft away and the window closes. "Stay"
lifts the asking and the writing resumes with
the draft whole.

Unkept words are reckoned honestly: for a new
note, a non-empty draft; for an opened note, a
draft that differs from the kept words it was
opened from — letter by letter, so a draft
typed and backspaced back to the very same
words is no difference and asks nothing. When
there are no unkept words — an empty new
draft, an opened note's draft unchanged —
Escape and the close mark close the window at
once, as they always have, with no asking.
The picking way has no draft and closes as it
always has. The guard is the editor's alone:
it stands in the shared close machinery only
where the forward window is the editor, in
its writing way, with unkept words — every
other window's close road is untouched. "Let
this note go" inside the editor keeps its
Stone 27 behavior exactly; it already asked,
and it still does. One honest edge: a kept
note's draft rubbed out to nothing cannot be
kept, as Enter itself refuses an empty note —
"Keep it" then speaks Enter's own plain word,
"Write the words of your note first.", lifts
the asking, and leaves the writing standing;
"Let it go" and "Stay" stand ready for it.

What changed: `src/cardnull.nifla` — the
`edunkept` reckoning beside the editor's
painter; the close asking painted in
`oneeditor` in Stone 27's shape; the guard at
the two close seams (the Escape chain, where
the editor's asking already stood in Escape's
way, and a guard block ahead of the editor's
close-mark reckoning in the pointer's chain);
the asking's own Enter and its arrow keys,
beside Stone 27's; its three rows in the
pointer's chain; and the typing and Backspace
roads, which no longer reach the draft while
the asking stands. The desk grows by the
asking's standing and pick at 544 and 548
(`src/pixface.nifla`'s ledger tells it; the
desk stands 552 bytes now). Stone 21's proof
was mended at the one step its scenario spent
the old silence — the over-long draft's
discard: Escape now raises the asking there,
and the scenario lets the draft go in the
asking, by key, before reading the discard as
it always did.

Proven by `prove-stone98.sh`, three boots at
the BIOS door with no disk fitted, the
asking's words and choices DECODED letter by
letter against the system's own letter shapes
(`proofs/stone98-boot1.py`,
`proofs/stone98-boot2.py`,
`proofs/stone98-boot3.py`). Boot 1: a new note
"abc" is written; Escape raises the asking —
its heading, the draft's words, and the three
choices decoded, "Stay" standing picked; a
press on "Stay" lifts it and the draft "abc"
stands whole; Escape raises it again; a press
on "Keep it" closes the window, and the
editor's picking list holds the kept "abc".
Boot 2: a new note "xyz" is written; Escape
raises the asking; a press on "Let it go"
closes the window, and the picking holds no
"xyz" — the window says no notes are kept
yet. Boot 3: a new note with nothing typed
closes at once on Escape, no asking; then a
note kept by the word 'note' is opened, one
letter appended, and Escape raises the asking
over the changed draft; "Let it go" by key
closes the window, and the note reopened
reads exactly as it was kept; a letter typed
and backspaced away leaves the draft
identical to the kept words, and Escape
closes the window at once, no asking.

Fail-before, executed, not supposed. A
scratch `git worktree` of this repo at Stone
97 (`5b64fe2`), with this stone's proof laid
over it, was built and booted. The editor
opened and wrote exactly as on this tree —
and there the roads parted: on that tree
Escape closed the window in silence over the
"abc" draft, no asking ever stood, and boot 1
FAILS there with five checks unmet, every one
of them a check on the asking or a choice it
offers. The scratch worktree was removed when
the run was done; the tree here stands as it
was found.

Spot checks, run sequentially on this tree:
the editor whole (Stone 21, with the mend
told above), letting a note go (Stone 27),
and the windows' roads (Stone 38) — all PASS.

### Stone 99 — Stepping Through the Verses

Milestone 4 continues. Stone 29's verse
window showed one of its twelve kept verses,
chosen by the day: miss a day and that verse
was gone for twelve days, and the window
offered no road to any other. This stone lets
the reader step through the twelve.

Opening the Verse window still lands on
today's verse, reckoned from the day exactly
as Stone 29 reckoned it. While the window
stands forward, the left and right arrow keys
step to the verse before / the verse after
among the twelve, wrapping at the ends:
before the first verse comes the twelfth, and
after the twelfth, the first. The reference
under the verse names the standing verse, as
it always has. The window's foot gains a
standing line in the manner of the Help
window's page foot — "Verse N of 12", N the
standing verse's number in verses.nifla's
order — on the window's last row, so the
reader can see where they stand and that
there is more. The window keeps its twelve
rows and every other measure.

The stepping is a sitting-only standing:
closing and reopening the window lands on
today's verse again, because every opening
lays the standing afresh from the day, as it
always has. Stone 29's honesty stands —
nothing is kept about which verse was seen;
no mark is made on any disk. No other
window's arrow roads change: the left and
right arrows were unclaimed in the house —
the files, editor, help, and Bible windows
move by the up and down arrows alone — and
the new road claims them only while the
verse window stands forward.

What changed: `src/cardnull.nifla` alone —
the verse window's painter (`oneverse`) lays
the foot's line under the reference, and the
main loop's key roads gain the left and right
arrows (75 and 77, arriving the same way the
up and down arrows arrive as 72 and 80),
guarded to the verse window standing forward,
stepping the standing at desk 336 around the
kept set by `versecount()`. No new keeping,
no desk growth: the standing the stepping
moves is the one Stone 29 already laid.

Proven by `prove-stone99.sh`, two boots at
the BIOS door with no disk fitted, the bench
clock pinned at 2026-11-15 — with the disc's
Eastern choice the desktop shows November 14,
2026, whose day count around the twelve
stands at the twelfth verse — the standing
verse's reference and foot DECODED letter by
letter against the system's own letter shapes
(`proofs/stone99-boot1.py`,
`proofs/stone99-boot2.py`). Boot 1: the word
'verse' opens the window on today's verse,
1 John 5:13, "Verse 12 of 12"; Right steps
past the set's end to Genesis 1:1, "Verse 1
of 12"; Right again to Psalm 23:1, "Verse 2
of 12"; Left steps back to Genesis 1:1. Boot
2: the window opens on today's verse; Left
steps to the verse before it, Hebrews 11:1,
"Verse 11 of 12"; Escape closes the window
and the word opens it again on today's verse
once more — nothing of the stepping was kept.

Fail-before, executed, not supposed. A
scratch `git worktree` of this repo at Stone
98 (`3bf15e1`), with this stone's proof laid
over it, was built and booted. The window
opened on the day's verse exactly as on this
tree — and there the roads parted: on that
tree no "of 12" foot stands in the window and
the arrow keys do nothing, today's verse
standing throughout; boot 1 FAILS there with
four checks unmet, every one of them a check
on the foot or the stepping this stone adds.
The scratch worktree was removed when the run
was done; the tree here stands as it was
found.

Spot checks, run sequentially on this tree:
the companion (Stone 52) and the windows'
roads (Stone 38) — all PASS. The verse
window's own proof (Stone 29) stands exactly
where it stands on a pristine Stone 98 tree
in this bench: every verse check passes —
the window at both word sizes, whole, its
reference plain — and one older check, the
settings window's closing read at the large
size, stands unmet there and here alike,
twice on the unmodified tree and once here;
it is not this stone's doing, and it is
recorded here rather than mended in passing.

### Stone 100 — The Help Words Catch Up

Milestone 4 continues, and pays a debt on
the record since Stone 31: "a future stone
that changes a window or a word must change
these words with it." Stone 53 grew the
help words to teach that day's desktop, and
the machine has gained much since that the
book never mentioned: the wire words
(Stones 68, 69, and 77), the face feather
and its errand to the neighbour (Stones 64
and 80), Chirpy the browser feather and
its wandering (Stones 85, 89, 90, and 91),
the stepping back (Stone 96), the door's
guard grown — the maker's seal standing
under the word 'signature:' (Stone 95) and
the house taking back a feather that stops
answering (Stone 94) — and the small graces
of Stones 97, 98, and 99. This stone
teaches all of it in the book.

Six new pages stand in the book, in its
topical order, in its plain-words voice —
short sentences for a first-day reader, no
stone numbers on the pages, every line at
most thirty-six letters, eleven lines to a
page, as the book has always kept. Page 5,
"Small kindnesses": the Calculator's Back
key, which takes back the last figure
typed and nothing more; the Editor asking
before it lets unkept words go — keep
them, let them go, or stay and write; and
the Verse window's left and right arrows
stepping to the verse before or after.
Page 6, "The face feather": the feather
that wears a face, asked in by the word
'face', painting its own words in the
feather window, answering a pressed
letter, and on Enter asking the neighbour
its name over the wire and showing the
answer. Pages 7 and 8, "Chirpy the
browser" and "Chirpy wanders on": typing
a page's name and pressing Enter to fetch
it, Space to read on a few lines at a
time; a page's links standing numbered,
followed by pressing their number; B
stepping back to the page behind; and the
asking's road — a neighbour's shelf
first, and if no neighbour answers, the
far shelf asked by number. Page 9, "The
door's guard": every feather checked at
the door before it may visit — its card
naming it and its maker, the door trying
the card, the maker's seal, and the
maker's true signature, the seal and the
signature both standing under the word
'signature:' on the card, and a stuck
feather taken back by the house. Page
13, "Words for the wire", stands in the
typed-words family where it belongs: net
telling whether a card stands and its
link stands; carry carrying a short
message to the road's far end and back;
greet sending a greeting to a neighbour
and listening for the answer; attend
watching, and answering.

Every standing page's words stand
unchanged: all eighty-eight old lines
stand word for word, in their order —
checked line by line against the book as
Stone 99 left it — the new pages laid
among them, so the old pages keep their
order and only their places move. No old
line needed correcting: none was plainly
false of the machine as it now stands.
The book stands at fourteen pages now:
`helppages()` in `src/helpwords.nifla`
gives 14, and the painter needed no
change — it has always painted the foot
from the words' own reckoning, "Page N
of M" with the true M. One piece of rot
outside the pages is fixed: the help
window's heading comment in
`src/cardnull.nifla` still named the
foot's standing ("Page 1 of 5"), five
pages and two growths out of date; it
now reads "Page N of M" — the standing
page's number and the whole count, as
the words library reckons them — words
that cannot rot. The words library's own
heading is brought up to date with it.

What changed: `src/helpwords.nifla` —
the six new pages and the count;
`src/cardnull.nifla` — the one comment.
Two older proofs were mended to the
grown book, as Stone 53 mended Stone
31's: Stone 31's first boot reckoned the
foot's count in fixed words ("Page 1 of
8") and turned a fixed seven turns to
the old last page — its feet now reckon
the count from the library itself, and
its walk turns on to the true last page
before reading the foot's First page
there; its second boot's feet reckon
from the library the same way. Stone
53's first boot keeps its count check,
now fourteen, and its fixed feet reckon
from the library too. No check was
weakened: every page of the grown book
is still decoded whole by both proofs,
exactly as before.

Proven by `prove-stone100.sh`, two boots
at the BIOS door with no disk fitted (the
bench's SeaBIOS wedges roughly half of
boots; a wedged scenario leaves by exit
2 and the shell relaunches it, up to five
tries). Boot 1: the word 'help' opens the
window; the pages are turned page by page
— the down arrow and presses on the
foot's More word — every NEW page
DECODED letter by letter against the
system's own letter shapes
(`proofs/stone100-boot1.py`) and compared
against the kept words in
`src/helpwords.nifla`, the foot's
standing decoded on every page with the
true new count, and on the Chirpy pages
the lines teaching Enter to fetch, Space
to read on, and B to step back named and
decoded on their own. Boot 2
(`proofs/stone100-boot2.py`): the first
page is decoded against its words as they
stood before this stone, written down in
the scenario itself — word for word as
before — under the new count at its foot,
"Page 1 of 14"; the down arrow turns to
the very last page, whose foot is decoded
standing at the book's end, "Page 14 of
14", its turning word offering First
page, the page itself the old resting
page.

Fail-before, executed, not supposed. A
scratch `git worktree` of this repo at
Stone 99 (`fddfa46`), with this stone's
proof laid over it, was built and booted.
The window opened and its pages turned
exactly as on this tree — and there the
roads parted: on that tree the book holds
eight pages and the new pages do not
stand; boot 1 FAILS there with four
checks unmet — the count reading 8, not
14, and the three named Chirpy lines
landing on old pages' words, every one
of them a check on what this stone adds.
The scratch worktree was removed when
the run was done; the tree here stands
as it was found.

Spot checks, run sequentially on this
tree: the help window's own proof (Stone
31, mended as above), the First Day's
proof (Stone 53, mended as above), and
the windows' roads (Stone 38) — all
PASS.

### Stone 101 — The Bible Names Its Verses

Milestone 4 continues. Stone 41's Bible
window painted each verse's words but
never its number, so nothing in the
window could be cited or found as a
person names it — "Jonah 2:8" named a
place the window itself never showed.
This stone paints the numbers.

In the reading pages, the first line of
every verse carries the verse's number
at its head — the number and a space,
then the verse's words — where the
number is the verse's true count within
its chapter: each chapter's first verse
is 1, and the count runs by the verses'
own order in the kept text. The wrapped
continuation lines of the same verse
carry no number; they begin with the
verse's next word, as they always have.
The verse's WEB words themselves are
untouched: the painter already reckoned
each verse's place from the kept text's
own parting mark, so no text data
changed at all — `src/bibletext.nifla`
stands byte for byte as Stone 41 left
it, and the numbers are reckoned from
the separation that was always there.

The page reckoning stays honest. The
number and its space take room on the
verse's first line, so that line wraps
narrower by the number's width — two
cells for verses 1 to 9, three for the
two-figure numbers — and the verses
reflow within their chapters. The
reckoning and the painting share the
one narrowed measure, as they have
always shared the one wrap measure, so
the foot's "Page N of M" reckons the
truth as it already does. As the book
falls out, the chapters' page counts
and the book's thirty pages stand as
they stood — a reckoned outcome, not
an assumed one: Jonah 3's lines grew
from fifty-two to fifty-three and
still fill six pages. A chapter still
begins on a fresh page, the contents
page is unchanged, and the head still
names "Jonah N". No other window
changes.

What changed: `src/cardnull.nifla` —
a new reckoning, `bibnumwidth`, of the
room a verse's number takes; the
verse-line reckoning (`bibverselines`)
wraps a verse's first line narrower by
that room; and the Bible window's
painter (`onebible`) lays the number
at the first line's head and the
verse's words after it, by the same
narrowed measure. One older proof was
mended to the reflowed book, as Stones
98 and 100 mended theirs: Stone 41's
first boot held the reading pages
written down line by line as Stone 41
laid them, and the honest reflow broke
that table. Its pages are now reckoned
from the bundled text itself, read out
of `src/bibletext.nifla` and wrapped as
the window wraps them — numbers and
all — and its feet reckon their count
from that reckoning; the reckoning,
run without the numbers, gives Stone
41's old table back exactly. No check
was weakened: every page that proof
visits is still decoded whole, line by
line. Stone 41's second boot needed no
mend — it reads only the contents page,
whose foot still names the true count.

Proven by `prove-stone101.sh`, two
boots at the BIOS door with no disk
fitted (the bench's SeaBIOS wedges
roughly half of boots; a wedged
scenario leaves by exit 2 and the shell
relaunches it, up to five tries). Boot
1 (`proofs/stone101-boot1.py`): the
word 'bible' opens the window and Enter
reads Jonah 1 — verse 1's first line
DECODED letter by letter standing as
"1 Now the word of Yahweh came to",
its continuation line beginning with
the word "Jonah", not a number, and
verse 2's first line standing as
"2 " followed by "Arise, go to
Nineveh". Boot 2
(`proofs/stone101-boot2.py`): the
contents page reads Jonah 2, its first
verse numbered 1 with "Then Jonah
prayed to Yahweh"; twelve turns of the
up arrow return to the contents page,
and Jonah 4 is read — its first verse
numbered 1 with "But it displeased
Jonah exceedingly", its second verse
numbered 2 on the same page, and five
turns on, verses 9 and 10 standing
with their true numbers on the
chapter's sixth page, the two-figure
10 among them.

Fail-before, executed, not supposed. A
scratch `git worktree` of this repo at
Stone 100 (`857e095`), with this
stone's proof laid over it, was built
and booted. The window opened and
Jonah 1 read exactly as on this tree —
and there the roads parted: on that
tree no number stands at any verse's
head; boot 1 FAILS there with three
checks unmet, every one of them a
check on the numbers this stone adds —
verse 1's first line reading "Now the
word of Yahweh came to J" with no
number before it. The scratch worktree
was removed when the run was done; the
tree here stands as it was found.

Spot checks, run sequentially on this
tree: the Bible window's own proof
(Stone 41, mended as above), the verse
window's stepping (Stone 99), and the
windows' roads (Stone 38) — all PASS.

### Stone 102 — Paint Learns to Erase

Milestone 4 continues. Since Stone 24 the
paint feather has painted one cell per
press in the chosen color, and the only
way back was the Clear word, which empties
the whole canvas — a single wrong cell
cost the whole picture its mending. This
stone gives Paint an Erase choice: one
cell at a time back to the ground.

Erase stands on the swatch row, beside
the six colors, in the four cells the row
has left — columns 62 to 65, the Black
swatch ending at 61 and the window's
region ending at 65. It is no seventh
color: its block is painted in the
canvas's own ground color (the light
gray an unpainted cell stands on) and
carries the letter E in black, so it
reads as a tool standing among colors,
not as one of them. Choosing it works
exactly as choosing a color works: a
press on its block rewrites the feather's
keeping — the figure at the cells' first
cell takes one more value, '6' — the
chosen star moves onto Erase's block,
where the E stood, and the words below
read "Color: Erase", in the standing
"Color: X" pattern. Choosing a color
again lays the E back and moves the star
home.

While Erase stands chosen, a press on a
canvas cell sets that one cell back to
the ground — the letter a space, the
color byte the canvas's own 119, exactly
the cell as it stood unpainted — instead
of painting it. A held drag erases along
its path the same way: the host has
always carried a drag as a road of press
visits, and each visit reckons the press
by the standing choice, so no new road
was needed. A press on a never-painted
cell leaves it ground and harms nothing.
And Erase is not an undo, said plainly:
there is no step back to a cell's former
color — a cell Erase touches is ground,
whatever it held, and only painting it
again brings a color back. Clear still
empties the whole canvas, exactly as it
always has.

The kept picture carries its erasures.
The host has kept the picture since
Stone 26 by persisting the feather's
painted region whole — every cell's
letter and color byte, written through
at each press visit — and an erased cell
is simply a ground cell in that region,
byte for byte the cell an untouched one
is, so a kept picture stands with its
erasures in it and reopens with them.
Verified in the code, not supposed: the
write-through copies rows 10 to 20 of
the cells entire, with no reckoning of
what any cell means. One honest wrinkle
was found and mended on the way: the
host's three reckonings of the kept
chosen-color figure — the press
write-through's in the main body, the
hard disk's `picload`, and the stick's
`upicload` — each held the figure to
'0' to '5' and would have laid '0' back
for a '6', so a picture kept while Erase
stood chosen would have reopened with
Red as the feather's keeping while its
own painted words still said Erase. All
three now let '6' stand, so the kept
choice round-trips whole, as the colors'
always have.

What changed: `src/paint-feather.nifla`
— Erase painted on the swatch row by
`paintpalette`, its name in
`paintcolorname`, its choosing on the
swatch row's presses, and the canvas
press erasing under it, with the
feather's header telling the new road;
`src/cardnull.nifla`, `src/diskkeep.nifla`,
and `src/usbstick.nifla` — the one
figure apiece in the kept-picture
reckonings, widened from '5' to '6' as
above (the disk library's telling
updated with it). Nothing else moves:
the six colors and their places, the
Clear word, the canvas's size and place
stand exactly as Stone 24 left them.

Proven by `prove-stone102.sh`, two boots
at the BIOS door (the bench's SeaBIOS
wedges roughly half of boots; a wedged
scenario leaves by exit 2 and the shell
relaunches it, up to five tries). Boot 1
(`proofs/stone102-boot1.py`), no disk
fitted: the window opens and Erase
stands beside the colors — its block
DECODED on the canvas's ground color,
its letter E DECODED against the
system's own letter shapes; Red is
chosen and a canvas cell pressed stands
Red; Erase is pressed — the words read
"Color: Erase", DECODED, and the chosen
star stands on Erase's block, DECODED
where the E stood; the Red cell pressed
stands ground again; a never-painted
cell pressed stays ground; Blue is
chosen — the E standing on Erase's block
again — and the erased cell pressed
stands Blue, painting unharmed after
erasing. Boot 2 (`proofs/stone102-boot2.py`),
on a keeping disk laid as Stone 26's
harness lays it: two cells painted Red,
Clear pressed — the whole canvas ground,
Clear unharmed; one cell repainted and a
second painted beside it; Erase chosen
and the first cell erased; then the kept
picture opened again from the files
window within the same sitting — the
erased cell stands ground, the
still-painted cell stands Red, and the
words still read "Color: Erase". The
shell then reads the disk's own bytes:
the picture store's region carries the
erased cell on the canvas ground (119)
and the painted cell in Red (68), its
header carries the chosen figure '6',
and the settings card and the notes page
stand unharmed beside it.

Fail-before, executed, not supposed. A
scratch `git worktree` of this repo at
Stone 101 (`97d0a90`), with this stone's
proof laid over it, was built and
booted. The window opened and Red
painted exactly as on this tree — and
there the roads parted: on that tree
there is no Erase choice and the
swatch-row spot stands bare panel;
boot 1 FAILS there with seven checks
unmet, every one of them a check on
what this stone adds — no ground-colored
block, no letter E, no "Color: Erase",
and the cell pressed under what should
have been Erase standing painted instead
of ground. The scratch worktree was
removed when the run was done; the tree
here stands as it was found.

Spot checks, run sequentially on this
tree: the paint feather's own proof
(Stone 24), the kept picture's proof
(Stone 26), and the doorstep's proof
(Stone 86) — all PASS.

### Stone 103 — Berths for Two More Feathers

Milestone 5 opens. Two more feathers are
coming — a pictures feather and a tunes
feather — and this stone builds no part
of either. It makes their room, and it
mends a table that was not telling the
truth. Nothing a feather does changes in
this stone; the five that ride the disc
behave exactly as before, and the proof
below holds them to it.

The room first. The BIOS doorman stages
each module on the low ground before
carrying it into the modules' row at
0x300000, and those stages are FULL:
they run contiguously from 0x10000 to
the protected-mode stack's top at
0x1F000 — settings, welcome, paint,
calculator, face, Chirpy, one against
the next, with no free ground between
them: what slack there is lies scattered
inside the sisters' own spans, a few
hundred bytes here and Chirpy's six
thousand there, none of it a stage a
new feather could stand in. Two more
stages do not fit, and shrinking the
sisters' spans to squeeze one in would
leave the second feather blocked and
the paint stage (198 bytes spare)
tighter than it already stands. So the two new feathers
will not stage low at all. They ride
the road Stone 84 built for the desktop
picture: staged in windows of 32 KiB
through the system stage at 0x20000,
each window carried up by the firmware's
own block move — not to a home of their
own, but straight into the modules' row,
in the row's next places after Chirpy.
The table at both doors now carries nine
entries: the eighth is the pictures
berth, the ninth the tunes berth. A
berth may stand EMPTY, and on the
shipped disc both do — no pictures or
tunes file rides yet, and neither
doorman refuses a disc for their
absence: the entry stands with its start
and end together at the row's end, and
the kernel reads both places in its
first breath (s7/l7, s8/l8) like its
sisters', routing nothing to them, for
no card names them yet. When a feather
comes to fill a berth, only its file
rides; the road and the reckoning
already stand. The build's stage law
grew with the row: the row's end is now
reckoned with both berths' files in it,
and a berth filled past the desktop
picture's home at 0x340000 is refused on
the ground, as a sister's growth would
be. One likeness to Stone 84 is kept
knowingly: the berths are staged in the
doorman's walk after the picture-mode
asking, on the same stretch of road as
the desktop picture itself, so on a
machine where no picture is asked for
the berths stand empty in the table even
if their files ride — the picture has
stood under that same condition since
Stone 84, and the feathers' bench road
is the picture road throughout.

The mend. The EFI doorman has, since
Stone 85, read Chirpy's file and copied
her bytes into the modules' row after
the face feather's — and its module
table stopped at six entries and never
pointed at her. On an EFI boot the
kernel's hands for module 6 came up
empty, Chirpy's image never stood, and
the word 'chirpy' was answered as though
no Chirpy rode the disc. Chirpy was
BIOS-only for nine stones and nothing
caught it, because every Chirpy proof
boots the BIOS door. The table at the
EFI door is laid honest now: nine
entries, Chirpy's own seventh among
them, the two berths after, and the
BIOS doorman's table — which named
Chirpy truly all along — grown to the
same nine, so both doors tell one truth.
Said plainly, as the stone found it:
until this stone, Chirpy never truly
stood on the EFI road.

What changed: `boot/cardnull-boot.asm`
— the two berths staged window by
window after the desktop picture, into
the row after Chirpy; the table's count
nine and its eighth and ninth entries
laid; a missing berth file lays an empty
berth and walks on, where a missing
sister still stops the door.
`boot/cardnull-efi.c` — Chirpy's missing
entry laid (the seventh), the two
berths' entries after it, the count
nine; the berths' files read gently, by
a reading that lets an absent file stand
as an empty berth instead of stopping
the machine. `src/cardnull.nifla` — the
first breath reads the eighth and ninth
modules' places into s7/l7 and s8/l8,
with the telling beside them; nothing
routes to them yet. `build-iso.sh` —
the berths' files (PICTURES_FILE,
TUNES_FILE, empty by default) laid on
the disc at both doors when a variant
disc provides them, and the stage law's
row reckoning extended over them.
Nothing else moves: no feather source,
no door reckoning, no window, no word.

Proven by `prove-stone103.sh`. On the
ground first, no boot: a variant disc
whose pictures berth is filled with a
300,000-byte dummy — a row that would
run into the desktop picture's home —
is REFUSED by the stage law. Boot 1
(`proofs/stone103-boot1.py`), the
shipped disc at the BIOS door: all five
feathers visit by their words, each
painting its own witness, and the
Shield reckons 5 let in / 0 turned away
— the laying moved nothing. Boot 2
(`proofs/stone103-boot2.py`), a variant
disc carrying two inert dummies in the
berths — 40,000 bytes in the pictures
berth, riding two windows through the
stage, and 9,000 in the tunes berth:
the desktop rises whole, the row's
first and last sisters (the welcome
feather, Chirpy) visit as on the
shipped disc, and the Shield reckons
exactly those two let in — the berths
are real, their carrying broke nothing
before them, and the inert dummies,
which no card stands at the head of,
are routed nowhere. Boot 3
(`proofs/stone103-boot3.py`), the
shipped disc at the EFI door under the
bench's OVMF: the word 'chirpy' brings
Chirpy through that door for the first
time — her own line DECODED in the
feather window — and the Shield reckons
her let in there.

Fail-before, executed, not supposed. A
scratch `git worktree` of this repo at
Stone 102 (`641651b`), with this stone's
proof laid over it, was built and run.
It fails before any boot: with no berth
law on that tree, the 300,000-byte
berth builds without a word, and the
proof stops there. Boot 3's scenario
was also run alone against that tree's
disc at the EFI door, and fails as the
bug says it must: the desktop rises,
the feather window stands — and Chirpy
does not visit; the Shield there reads
"Feathers let in since this rising: 0".
The scratch worktree was removed when
the runs were done; the tree here stands
as it was found.

Spot checks, run sequentially on this
tree: Paint's erasing (Stone 102), the
Help words (Stone 100), Chirpy's first
fetch (Stone 85), the EFI door's own
proof (prove-efi.sh), and the disc's
proof (prove-iso.sh) — all PASS.

### Stone 104 — The Pictures Feather

The pictures berth Stone 103 laid stands
filled. A sixth feather rides the disc
now — the pictures feather, a guest like
her sisters, reached by her word alone:
'pictures' (a word of her own, not the
host picture window's 'picture'; the two
stand side by side, as the paint feather
and its window do). She has a window of
her own — the fifteenth — because the
shared feather window's five rows cannot
hold what she shows: Paint's kept
picture is eleven rows of cells, and her
canvas carries seven of them whole. The
start menu gains no row for her: its
Picture row opens the host's window, as
it always has, and one name honestly
opens one window. Her help pages are
not this stone's (they come with the
milestone's help stone), and she does
not join the Tab round yet.

What she shows is the one kept picture —
the picture Paint keeps, and no other.
No gallery stands in Cardnull to show:
one picture is kept, and she shows that
one, honestly, or says plainly that none
stands kept. The fare cannot be fetched
by the feather herself: no feather reads
the disc or the stick, and she does not
pretend to. The host couriers it, the
Chirpy payload way. The word asks her
opening visit (gift 1), in which she
paints her name and her empty canvas;
the host then lays the kept picture into
her cell block's unshown rows — its
length (1,144 bytes of cell pairs,
Paint's painted region whole), the
picture's name beside it, and the
picture's pairs from row 2 on, each pair
in the region's own order — and asks the
answering visit: gift 5001, in which she
paints the picture onto her canvas
herself under its name, or gift 5000,
in which she paints the plain telling —
"No picture stands kept yet." — with two
more lines saying how a picture comes to
stand kept. The desktop picture cannot
ride this road: it is no kept picture,
it stands in no store a courier can
carry from, and nothing here reaches
for it.

One fault the bench found before the
proof could pass, said plainly. The
window paints the feather's cells
through the block's address kept in the
desk at 560, and the first build read
that address by the qword its sisters
read at theirs — but this window's place
pair stands immediately after the
address at 564, so the qword's upper
half was the window's own left column,
and the first visit's repaint read wild
ground and the machine reset on the
spot, back to its rising, with every
trace wiped. The calculator's slot is
followed by a standing that rests at 0,
and this one is not. The address is read
by its dword alone now, and the ledger
says why beside it.

What changed: `src/pictures-feather.nifla`
— the feather herself: her card (the name
'pictures-feather'), her own drawing
tools, her keeping in her block's first
cell, the payload's reckoning in its
unshown rows, and her three paintings —
the opening's name and empty canvas, the
plain telling, and the kept picture
under its name. `src/featherdoor.nifla`
— `picturesmark()`, her door, byte-exact
as her sisters'. `src/commands.nifla` —
the word 'pictures' is kind 33.
`src/cardnull.nifla` — the fifteenth
window: her standing in the desk
(552–571, and the desk stands 572 bytes
now), her place laid like the tunes
window's, her painter carrying the
feather's cells 1:1 as the calculator
window's does, the word's dispatch, her
close mark, and her receiving — the
opening visit, the courier's laying,
and the answering visit, through the
same door and the same Shield reckoning
as her sisters'. The lift knows her
card's name now, and routes her module
— the eighth, from Stone 103's berth —
to her own hands. `src/pixface.nifla` —
her ledger entry in the desk.
`build.sh` — she is compiled, sealed,
and signed like her sisters.
`build-iso.sh` — her file rides by
default now (PICTURES_FILE names
`build/pictures.feather`), at both
doors, through the berth Stone 103
laid. Nothing else moves: no other
feather, no other window, no other word.

Proven by `prove-stone104.sh`, at the
BIOS door. Boot 1 (`proofs/
stone104-boot1.py`), no disk fitted:
the word 'pictures' opens her window —
the fifteenth, her own title DECODED —
the feather visits, her name stands in
her own painting, DECODED, and with no
picture kept anywhere the plain telling
stands where the picture would, its
lines DECODED whole; the close mark
closes her window, and the Shield
reckons the opening's whole
conversation: 2 let in (the opening
visit and the no-picture answering
visit), 0 turned away. Boot 2
(`proofs/stone104-boot2.py`), one
keeping disk prepared with the settings
card and one known kept picture named
"garden": the word opens the window,
the host couriers the picture, and the
feather paints it — the picture's name
stands on its line, DECODED ("Picture:
garden"), and the canvas stands cell
for cell as the disk's picture store
holds it, every letter DECODED and
every empty cell's ground read off the
glass against the store's own bytes.

Fail-before, executed, not supposed. A
scratch `git worktree` of this repo at
Stone 103 (`b828839`), with this stone's
proof laid over it, was built and run.
It fails at its first boot: the word
'pictures' is not known there, no window
opens, no feather visits, and the Shield
there reads "Feathers let in since this
rising: 0". The scratch worktree was
removed when the run was done; the tree
here stands as it was found.

Spot checks, run sequentially on this
tree: the berth laying and the EFI
mend (Stone 103), Paint's erasing
(Stone 102), and Chirpy's first fetch
(Stone 85) — all PASS.

### Stone 105 — The Tunes Feather

The tunes berth Stone 103 laid stands
filled. A seventh feather rides the disc
now — the tunes feather, a guest like
her sisters, reached by her word alone:
'hymns' (a word of her own, not the host
tunes window's 'tunes'; the two stand
side by side, as the pictures feather
and the host's picture window do). She
has no window of her own: she shares the
feather window with the welcome, face,
and Chirpy feathers, whose five rows fit
her exactly — the panel's ground, her
name's line, and the three hymns' rows.
The start menu gains no row for her:
its Tunes row opens the host's window,
as it always has, and this feather is
reached by its word alone, as Face and
Chirpy are. Her help pages are not this
stone's (they come with the milestone's
help stone).

What she holds is names and the pick
only — and that is said plainly, because
it is the stone's whole honesty. There
is no door call for sound: a feather
cannot sound a note, and this one does
not pretend to. All note data stays
host-side, where it already lives —
tunename, tunelen, tunenote, and
playtune in the main body; the feather
carries no pitch, no length, no divisor.
Her opening visit (gift 1) paints her
name — "I am the tunes feather." — and
the three hymns by name on rows 17 to
19: Amazing Grace, Jesus Loves Me, Joy
to the World, the pick (the first hymn
until one is chosen) marked with a '>'
before its name, and kept in her block's
row 0. While her face stands forward,
the figures '1', '2', and '3' are
carried to her as key visits (gift 2000
plus the figure's byte, the Face/Chirpy
key-courier road; only the three figures
are carried — every other key is the
typing's own), and the pick and its mark
move; the host, which couriered each
figure itself, mirrors the pick in its
own standing. Enter is her singing key,
claimed by the host as Face's errand key
and Chirpy's fetch key are claimed: it
asks the singing visit — gift 6000, in
which she paints "Singing: " and the
picked hymn's name — and then the HOST
sings, its own playtune of the mirrored
pick, the desktop waiting as it waits
for every singing in this house; and
when the singing ends the host asks the
sang visit — gift 6001, in which she
paints "Sang: " and the name again. (The
survey proposed 5000 and 5001 for this
bracket; those are the pictures
feather's gifts now, so the bracket
stands at 6000 and 6001 — the one place
this stone's numbers differ from the
survey's, and the shape is otherwise
hers.) If a name here and the host's
table ever drifted, the pick is a number
across the desk, so the worst case is a
mislabeled name; the notes stand in one
place only.

Proven by `prove-stone105.sh`, at the
BIOS door. Boot 1 (`proofs/
stone105-boot1.py`): the word 'hymns'
opens the feather window with her own
painting — her name and the three
hymns' names DECODED, the pick's mark on
the first hymn; the figure '2' moves
the mark to the second hymn's row,
DECODED; Enter sings: "Singing: Jesus
Loves Me" stands DECODED, the host
sings, and "Sang: Jesus Loves Me" stands
DECODED after it — the bracket's two
visits in their order, and the span
between them measured by the clock at
10.0 seconds, against the tune's
reckoned length (about ten and a half).
The bench cannot hear, and this proof
does not claim to: it measures the
singing by its honest measurable
shadow — the bracket visits in order,
and the duration the singing holds
between them (Stone 55's standing
truth). The Shield reckons the whole
conversation: 4 let in (the opening, the
figure's, the singing, and the sang
visits), 0 turned away. Boot 2
(`proofs/stone105-boot2.py`): 'hymns'
and 'tunes' open their different
standings in turn, each whole — the
feather in the feather window, the
host's window at its own place — and
the host window still sings by press,
Amazing Grace held for its reckoned
length, measured by the clock the same
way.

Fail-before, executed, not supposed. A
scratch `git worktree` of this repo at
Stone 104 (`f7d873b`), with this stone's
proof laid over it, was built and run.
It fails at its first boot: the word
'hymns' is not known there, no feather
visits, and the Shield there reads
"Feathers let in since this rising: 0".
The scratch worktree was removed when
the run was done; the tree here stands
as it was found.

Spot checks, run sequentially on this
tree: the pictures feather (Stone 104),
the berths (Stone 103), and Chirpy's
first fetch (Stone 85) — all PASS.
(Stone 104's proof wanted one re-run:
its first run read the pictures window's
body blank in the breath before the
answering visit's painting stood, while
its own Shield reckoning in that same
run showed the opening's two visits let
in; the re-run passed whole. The flake
is in that proof's immediate reading,
not in either feather.)

### Stone 106 — Help Words Catch Up Again

Milestone 5 continues, and pays the
help book's debt a second time. Stones
104 and 105 gave the machine two new
feathers — the pictures feather and the
tunes feather — and the book that
teaches the whole desktop in plain
words never mentioned either. This
stone teaches both, the Stone 100 way:
two new pages appended at the book's
END, so no standing page moves or is
reworded. The book stands at sixteen
pages now: `helppages()` in
`src/helpwords.nifla` gives 16, and the
painter needed no change — it has
always painted the foot from the words'
own reckoning, "Page N of M" with the
true M, and its turning bounds follow
the same count.

Page 15, "The pictures feather": the
word 'pictures', typed in the Terminal
and asked in with Enter; she is
checked at the door like every feather;
she has her own window, and no row in
the menu; she shows the one picture
Paint keeps — the house carries it to
her, and she paints it there — and if
none is kept, she says so. Page 16,
"The tunes feather": the word 'hymns',
typed and asked in the same way; she
stands in the feather window with her
sisters, and names three hymns —
Amazing Grace, Jesus Loves Me, and Joy
to the World; the figure keys 1, 2,
and 3 move her pick; and on Enter she
asks, in the book's own honest
sentence: the house sings; she holds
no notes. Every line stands at most
thirty-six letters, eleven lines to a
page, as the book has always kept, and
every one of the old book's 154 lines
stands byte for byte as it stood — the
new lines are places 154 to 175, laid
after them, checked line by line
against the book as Stone 105 left it.

Two stale comments the milestone's
survey flagged are made true:
`build.sh`'s library list and the help
window's heading comment in
`src/cardnull.nifla` both still
described the help words as "eight
short pages"; both now say sixteen.
The words library's own heading is
brought up to date with them.

Two older proofs were mended to the
grown book, as Stone 100 mended Stones
31 and 53 before it, no check weakened.
Stone 53's first boot keeps its count
check, now sixteen (its pages were
always read from the library itself).
Stone 100's proof pinned its own
stone's count: its first boot's count
check now names sixteen, and its
second boot reckons the count from the
library, walks on to the true last
page, and decodes the old resting page
standing at its own place, page 14, as
the walk passes it — its first page
still pinned word for word in the
scenario itself. Stone 31's proof
needed no mend: Stone 100 already
taught it to reckon the count from the
library, and it walks the grown book
whole.

Proven by `prove-stone106.sh`, two
boots at the BIOS door with no disk
fitted (the bench's SeaBIOS wedges
roughly half of boots; a wedged
scenario leaves by exit 2 and the shell
relaunches it, up to five tries). Boot
1 (`proofs/stone106-boot1.py`): the
word 'help' opens the window; the pages
turn page by page — the down arrow and
presses on the foot's More word — and
both NEW pages are DECODED letter by
letter against the system's own letter
shapes and compared against the kept
words in `src/helpwords.nifla`, the
foot's standing decoded on every page
with the true new count; on the
pictures page the lines teaching her
word and the door check, and on the
tunes page the lines teaching the
figure keys and the house singing, are
named and decoded on their own. Boot 2
(`proofs/stone106-boot2.py`): the first
page is decoded against its words as
they stood before this stone, written
down in the scenario itself — word for
word as before — under the new count
at its foot, "Page 1 of 16"; the down
arrow turns to the very last page,
whose foot is decoded standing at the
book's end, "Page 16 of 16", its
turning word offering First page, the
page itself the new tunes page.

Fail-before, executed, not supposed. A
scratch `git worktree` of this repo at
Stone 105 (`2c672de`), with this
stone's proof laid over it, was built
and booted. It fails at its first
boot: the book there holds fourteen
pages, and the proof's first check
reads it so — "the library keeps
sixteen pages of help words (read:
14)" — the two new pages not standing.
The scratch worktree was removed when
the run was done; the tree here stands
as it was found.

Spot checks, run sequentially on this
tree: the tunes feather (Stone 105),
the pictures feather (Stone 104), the
help words' own catch-up (Stone 100,
mended as above — its first run here
failed on that one pinned count check
alone, every page it decodes standing
exact; mended, it passes whole), the
help window's own proof (Stone 31),
and the First Day (Stone 53, mended as
above) — all PASS.

### Stone 107 — The Pictures Window Joins the Round

The pictures feather's window takes its
place in the rounds of the desktop. Since
Stone 104 the window stood fifteenth on
the face but outside them all: the Tab
round's reckoning still counted fourteen,
so Tab passed it by forever; the Escape
road's chain of closings ended at the
tunes window, so Escape — the key that
closes every other window — passed it by
too; and the bar's chips stopped at the
tunes window's slot, so the bar never
spoke its name. Stones 56 and 61 brought
the host tunes window into the same three
places, and this stone follows their road
exactly, in `src/cardnull.nifla` alone.

The round now counts fifteen: the search
runs while its count stands under
fifteen, the candidate wraps past fifteen
back to one, the fifteenth place reads
the pictures window's standing at desk
552, and the success exit is the bound
itself, fifteen — counted as Stone 54's
lesson taught. The comment above the
round grows its line: grown at Stone 107
to fifteen, the pictures window named
last before the round again.

The Escape chain carries one new block,
standing immediately after the tunes
window's, in that block's own shape: it
clears the pictures window's open flag
(desk 552) and nothing else of the
window's estate — the feather's cells
stand in their block exactly as the
close-mark road leaves them, so the word
'pictures' opens the window on them
again, asking the feather's visits
afresh. The first reckoning is the first
windows' own: the welcome comes forward
if it stands open, else the feather, else
the files, else the settings, else
nothing. When none of those stands open,
the fallback reckoning settles the
forward place in its turn — the tunes
window first (the new name in the list,
standing where the tunes' own closing
could not name the pictures'), then the
picture window, the Shield, the Bible,
the terminal, the help window, the
calculator, the verse window, the paint
window, and the editor — each settling in
sequence, so the last-named open window
of the list is the one that stands
forward. One painting of the windows ends
the block, as in every closing of the
chain. The chain's header comment now
names the pictures window among Escape's
closings.

The bar gains its thirteenth chip: slot
12 of `chipwin`/`chipname` speaks for the
fifteenth window and carries its own
plain name, "Pictures" — eight letters,
fitting as its sisters' names fit — and
the two reckonings that walk the slots,
the chips' painting and the pointer's
pressing on a chip, now walk thirteen, so
a press on its chip raises the window
like any other. The tunes feather gains
nothing here and needs nothing: she
shares the feather window, which has
stood in the round since the round began,
and she is not a window of her own. The
pictures feather herself, her gifts, and
her paintings stand exactly as Stone 104
left them; her drag and her close mark
already followed the generic window
reckonings and are proven, not assumed,
by her own stone's proof standing whole
below.

One sibling gap was found on this stone's
road and is recorded here for the stones
ahead, in Stone 61's own spirit:
succession INTO the pictures window is
incomplete in the Escape chain. The
closings of the other windows carry
fallbacks of their own that never test
the pictures window's flag (desk 552), so
closing one of those windows with only
the pictures also open leaves no window
forward, instead of bringing the pictures
forward in its place — the same gap the
tunes window stood in between Stones 61
and 62. It is named here as a known gap,
and not mended in this stone.

Proof (prove-stone107.sh, two boots off
the shipped disc, the bench's SeaBIOS
wedge relaunched up to five tries as the
house's proofs now do): boot 1 opens the
pictures window by its word — its chip
decoded on the bar — then the tunes and
help windows, and Tab alone walks the
round: the terminal forward, the tunes
forward, then the pictures window forward
(the step this stone adds, witnessed by
its title and by its title bar's own blue,
for a behind window's white letters on
their gray bar are no witness), Tab on to
the welcome, and once more to the feather
— the round whole at fifteen, ten checks.
Boot 2 closes the window by Escape eight
ways and seven more: the word opens it,
its chip on the bar; Escape puts it away,
chip and all, and the welcome stands
forward again in its place; the word
opens it a second time and Escape puts it
away a second time; then the fallback
reckoning is exercised the way Stone 61's
second boot exercised the tunes' — the
welcome and the feather closed by Escape
in turn, the help window and the pictures
window opened by their words, and Escape
on the pictures leaving the help window
forward, the fallback settling the
terminal first and the help window after
it, the later settling standing. Fifteen
checks there, and the proof passes whole.

Fail-before, executed, not supposed. A
scratch `git worktree` of this repo at
Stone 106 (`7b82195`), with this stone's
proof laid over it, was built and run. It
fails at its first boot: no "Pictures"
chip stands on the bar there, Tab steps
from the tunes window straight past the
pictures window (its title bar never
stands blue), and the round's later steps
land one window early. The scratch
worktree was removed when the run was
done; the tree here stands as it was
found.

Spot checks, run sequentially on this
tree: the help words' catch-up (Stone
106), the tunes feather (Stone 105), the
pictures feather (Stone 104, passing
whole on its first run here), the tunes
window's joining of the cycle (Stone 56),
and its Escape close (Stone 61) — all
PASS. No predecessor proof needed a mend:
none of them pins the round's count, the
chain's length, or the chips' number in a
way this stone changes.

Bench-proved only, as every stone:
Tyler's witness in UTM — the pictures
window coming forward at his own Tab key
and closing at his own Escape — is still
to come.
