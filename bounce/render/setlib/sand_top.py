"""sand_top: Top Town, on the sand in the upper bulb of the hourglass (saved set; metadata in sand_top.json).

Actors on a gold-and-white plaza around the origin. Behind them (-y) the hole: a sand funnel at (0, -30) (rim radius
14, 12 deep) sliding down to the neck, with the gold pulley at (11, -19) where the buckets come up. White mansions
with gold roofs all around, a gold fountain on screen-left. The glass bulb widens up to a dark wooden cap far above.
Built for "hourglass" (2026-12-05).
"""
import math

import hourglass_kit as H
import sets_school as K
from sets import Batch, plane

HX, HY, HR = 0.0, -30.0, 14.0


def build(rng, lk):
    m = H.materials()
    G = Batch("st_ground")                                   # sand tiles everywhere except the hole
    for i in range(-8, 8):                                  # small tiles only near the hole, big slabs beyond
        for j in range(-16, 0):
            x, y = i * 2.0 + 1.0, HY + j * 2.0 + 17.0
            if math.hypot(x - HX, y - HY) < HR - 0.6:
                continue
            G.box((x, y, -0.1), (2.02, 2.02, 0.2), m["sand"])
    for (cx, cy, sx, sy) in ((0, -46 - 200, 900, 400), (0, -14 + 300, 900, 600), (-16 - 300, -30, 600, 32),
                             (16 + 300, -30, 600, 32)):
        G.box((cx, cy, -0.1), (sx, sy, 0.2), m["sand"])
    G.build()
    F = Batch("st_funnel")
    F.cone((HX, HY, -12.0), 1.6, HR + 0.6, 12.05, m["sand"], sides=40)
    F.build()
    plane("st_neck", HX - 1.7, HY - 1.7, HX + 1.7, HY + 1.7, -11.9, m["dark"])
    P = Batch("st_plaza")
    P.box((0, 2, 0.04), (34, 16, 0.08), m["white"])
    for k in range(-8, 9):
        P.box((k * 2.0, 2, 0.06), (0.15, 16, 0.1), m["gold2"])
    P.box((-24, -6, 1.0), (7, 7, 2.0), m["white"])          # fountain
    P.cone((-24, -6, 2.0), 2.2, 1.0, 4.0, m["gold"], sides=16)
    P.cone((-24, -6, 6.0), 0.4, 1.4, 1.2, m["gold"], sides=16)
    P.box((HX + HR + 2, HY, 0.6), (1.0, 18, 1.2), m["gold2"])   # rope barrier posts around the hole
    P.box((HX - HR - 2, HY, 0.6), (1.0, 18, 1.2), m["gold2"])
    P.build()
    B = Batch("st_mansions")
    for (x, y, yaw) in ((-30, -24, 20), (32, -22, -20), (-44, -8, 45), (44, -6, -45), (-24, -54, 5), (26, -56, -5),
                        (-56, -34, 50), (58, -34, -50), (-36, 22, 160), (38, 24, -160), (-70, 4, 80), (72, 6, -80),
                        (0, -66, 0)):
        H.mansion(B, m, x, y, yaw)
    for k in range(18):                                     # little gold-leaf trees
        a = rng.uniform(0, 2 * math.pi)
        r = rng.uniform(30, 90)
        x, y = math.cos(a) * r, math.sin(a) * r - 20
        if y > -4 and abs(x) < 28:
            continue
        B.box((x, y, 1.6), (0.6, 0.6, 3.2), m["wood"])
        B.cone((x, y, 3.0), 2.2, 0.4, 4.2, m["leaf"], sides=8)
    B.build()
    H.glass_bulb(m, 0, -30, -20, 95, 170, 200)
    C = Batch("st_cap")
    C.cone((0, -30, 180), 175, 175, 4, m["wood"], sides=48)
    C.build(shadows=False)
    K.text("TOP TOWN", (26, -17.4, 8.0), 1.3, "#b45309")
    H.prop("pulley", (11, -19, 0), yaw=-30)
