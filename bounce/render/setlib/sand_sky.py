"""sand_sky: the hourglass world from outside, floating in a warm sky over a sea of clouds (saved set; metadata in
sand_sky.json). The hourglass itself is a prop so it can flip: a beat's props
[{"prop": "hourglass_big", "name": "hourglass", "pos": [0, -60, 44]}] (+ "path" [[t, x, y, yaw, z, pitch]] to flip
it) and frames [{"name": "hg", "pos": [0, -60, 0], "size": [62, 62, 90]}], shot {"on": "prop:hg", "size": "wide"}.
Far away, faint silhouettes of OTHER hourglasses (the ending's mystery). Built for "hourglass" (2026-12-05).
"""
import math

import hourglass_kit as H
from sets import Batch, plane, _noise_mat, mat


def build(rng, lk):
    cloud = _noise_mat("ss_cloudsea", "#ffe9cf", "#f5c9a0", scale=3.0, rough=0.9, bump=0.5, detail=6)
    plane("ss_sea", -3000, -3000, 3000, 3000, -30.0, cloud)
    B = Batch("ss_puffs")
    puff = mat("ss_puff", "#fff1de", 0.95)
    for k in range(60):
        a = rng.uniform(0, 2 * math.pi)
        r = rng.uniform(90, 700)
        B.cone((math.cos(a) * r, -60 + math.sin(a) * r, -32), rng.uniform(12, 40), rng.uniform(4, 14),
               rng.uniform(6, 18), puff, sides=10, rot=rng.uniform(0, 1))
    B.build(shadows=False)
    far = mat("ss_far", "#9d7f8f", 0.9)
    F = Batch("ss_far_glasses")
    for (x, y, s) in ((-420, -900, 1.0), (520, -1100, 1.3), (-900, -1500, 1.6), (150, -1700, 1.1)):
        F.cone((x, y, 0), 28 * s, 3 * s, 40 * s, far, sides=16)
        F.cone((x, y, 40 * s), 3 * s, 28 * s, 40 * s, far, sides=16)
        F.box((x, y, 81 * s), (62 * s, 62 * s, 3 * s), far)
        F.box((x, y, -1.5 * s), (62 * s, 62 * s, 3 * s), far)
    F.build(shadows=False)
