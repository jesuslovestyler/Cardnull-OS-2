# Stone 58 proof, boot 1: the wedged road,
# witnessed.
#
# The bench's SeaBIOS, set to boot from CD with a
# USB device on an xHCI controller, stills itself
# after its 'Booting from DVD/CD...' line and
# before any boot sector runs — the frame frozen
# at the firmware's text measure, 720 by 400,
# forever. This scenario simply watches for the
# desktop for a long count and records that it
# never comes, and that the frame stands at the
# text measure: the disease, named on the bench,
# so the road in boot 2 is chosen with open eyes.
BLUE = (0, 0, 170)

d = waitdump(lambda d: d is not None and d[0] == 1024
             and count(d, BLUE) > 5000, 45)
if d is not None:
    # Stone 83: the wedge is the firmware's mood, not
    # its law — it strikes about half of these boots,
    # and the census's run rose clean. A boot that
    # rises has witnessed nothing either way: it is
    # this witness's no-verdict, named plainly (exit
    # 2), and the shell relaunches the boot to witness
    # the wedge — the mirror of Stone 49's relaunch,
    # which relaunches wedges to witness a rising.
    import sys
    print("NO WEDGE: the desktop rose on the CD road this try")
    sys.exit(2)
expect(d is None,
       "the desktop never rises on the CD road with a USB "
       "device on the xHCI controller")

d = dump()
expect(d is not None and d[0] == 720,
       "the frame stands frozen at the firmware's text "
       "measure (720 wide), the wedge itself")

done()
