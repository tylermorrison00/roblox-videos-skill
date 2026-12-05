"""sand_bottom: Bottom Town, inside the lower bulb of the giant hourglass (saved set; metadata in sand_bottom.json).

Actors dig on the sand around the origin. Behind them (-y) the sand stream pours from the neck high above onto a big
dune at (0, -34); Pell's shack is at (-11, -12) right under it, more shacks around, the bucket chain climbs into the
sky at (13, -26). The curved glass wall of the bulb rings everything (radius 150, narrowing to the neck at z 190).
Built for "hourglass" (2026-12-05).
"""
import math

import hourglass_kit as H
import sets_school as K
from sets import Batch, plane


def build(rng, lk):
    m = H.materials()
    plane("sb_sand", -900, -900, 900, 900, 0.0, m["sand"])
    H.glass_bulb(m, 0, -34, -2, 150, 5, 192)
    H.stream(m, 0, -34, 0, 192, r=2.6)
    D = Batch("sb_dunes")
    D.cone((0, -34, 0), 26, 3.5, 9.0, m["sand"], sides=24)          # the pile under the stream
    D.cone((0, -34, 9.0), 3.5, 2.6, 1.0, m["sand_dark"], sides=16)
    H.dunes(D, m, rng, 40, 24, 140, keep=lambda x, y: y > -6 and abs(x) < 26 + 0.4 * y)
    D.build()
    B = Batch("sb_huts")
    H.hut(B, m, -11, -12, 15, rng, buried=1.6)                      # Pell's shack, under the stream
    for (x, y, yaw) in ((-26, -8, 30), (22, -10, -25), (-36, -26, 40), (34, -24, -40), (-20, -46, 10),
                        (24, -50, -10), (-50, -10, 70), (52, -6, -70), (-44, -50, 30), (46, -46, -30),
                        (-62, -30, 60), (64, -28, -60), (-30, 22, 160), (32, 24, -160)):
        H.hut(B, m, x, y, yaw, rng, buried=rng.uniform(0.6, 1.8))
    for k in range(10):                                              # shovels stuck in the sand, crates
        x, y = rng.uniform(-40, 40), rng.uniform(-30, -6)
        if abs(x) < 9:
            continue
        B.box((x, y, 1.2), (0.25, 0.25, 2.4), m["plank2"], yaw=rng.uniform(0, 90))
        B.box((x, y, 0.4), (0.9, 0.2, 0.8), m["tin"], yaw=rng.uniform(0, 90))
    B.build()
    K.text("BOTTOM TOWN", (-26, -4.4, 6.6), 1.3, "#fde68a")
    H.prop("bucket_chain", (13, -26, 0), yaw=-20)
    H.prop("bucket", (5.5, -6, 0), yaw=20)
    H.prop("bucket", (-6.5, -5, 0), yaw=-30)
    H.prop("bucket", (9, -9, 0), yaw=60)
