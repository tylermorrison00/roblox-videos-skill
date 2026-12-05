"""sand_neck: the narrow glass neck of the hourglass, for the climb (saved set; metadata in sand_neck.json).

A glass tube (radius 9) stands on the origin from z -40 up to z 60, where it opens into the upper bulb (the underside
of Top Town's sand hangs above, z 60+). The sand stream pours down at (0, -4) just behind the climber; clumps of sand
fall around it. Far below, through the glass, the Bottom Town dune. A climber flies up the tube ({"do": "fly", "h"}).
Built for "hourglass" (2026-12-05).
"""
import math

import hourglass_kit as H
from sets import Batch, plane


def build(rng, lk):
    m = H.materials()
    plane("sn_floor", -900, -900, 900, 900, -40.0, m["sand"])
    H.glass_bulb(m, 0, -2, -40, 9, 9, 100, rings=False)
    R = Batch("sn_rings")
    for z in range(-30, 60, 12):                             # gold bands on the neck: they show the climb height
        for k in range(48):
            a = 2 * math.pi * (k + 0.5) / 48
            R.box((9 * math.cos(a), -2 + 9 * math.sin(a), z), (1.25, 0.35, 0.5), m["gold"], yaw=math.degrees(a) + 90)
    R.build(shadows=False)
    H.glass_bulb(m, 0, -2, 60, 9, 120, 70)
    S_ = Batch("sn_topsand")                                 # Top Town's sand seen from below, funnelling in
    S_.cone((0, -2, 60), 3.0, 110, 60, m["sand"], sides=48)
    S_.build()
    H.stream(m, 0, -4.5, -40, 61, r=2.4)
    D = Batch("sn_dune")
    D.cone((0, -4.5, -40), 40, 3, 14, m["sand"], sides=24)
    D.build()
    for k in range(26):                                      # clumps falling beside the stream
        a = rng.uniform(0, 2 * math.pi)
        r = rng.uniform(2.8, 5.0)
        H.prop("sand_clump", (math.cos(a) * r, -4.5 + math.sin(a) * r * 0.6, rng.uniform(-10, 58)),
               scale=rng.uniform(0.5, 1.1))
