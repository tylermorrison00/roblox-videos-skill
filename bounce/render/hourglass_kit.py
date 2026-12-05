"""Shared pieces for the hourglass sets (sand_bottom, sand_top, sand_neck, sand_sky). Built for "hourglass"
(2026-12-05): a world inside a giant hourglass. Bottom Town digs under the falling sand; Top Town lives on it."""
import math

import proplib as PL
import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, _noise_mat, plane


def materials():
    return dict(
        sand=_noise_mat("hg_sand", "#d9b475", "#ecd09a", scale=14.0, rough=0.95, bump=0.35, detail=5),
        sand_dark=_noise_mat("hg_sand_dark", "#b98f55", "#d2a96a", scale=10.0, rough=0.95, bump=0.3),
        stream=emit_mat("hg_stream", "#f2d394", 0.9),
        stream_core=_noise_mat("hg_stream_core", "#e2bd7f", "#f6dca4", scale=6.0, rough=0.7, bump=0.2),
        glass=PL.glass_mat("hg_wall_glass", "#e6f6ff", 0.13),
        rim=mat("hg_rim", "#fff7e0", 0.1, emit=0.6),
        plank=mat("hg_plank", "#8b5e34", 0.9), plank2=mat("hg_plank2", "#6f4a29", 0.9),
        tin=mat("hg_tin", "#7c7f86", 0.5), cloth=mat("hg_cloth", "#a8432f", 0.9),
        white=mat("hg_white", "#f8fafc", 0.45), gold=mat("hg_gold", "#f5c542", 0.25, spec=0.8),
        gold2=mat("hg_gold2", "#d9a514", 0.3, spec=0.8), red=mat("hg_red", "#b91c1c", 0.5),
        dark=emit_mat("hg_dark", "#120b05", 1.0), wood=mat("hg_wood", "#5a3517", 0.8),
        window=emit_mat("hg_window", "#ffd27a", 1.6), leaf=mat("hg_leaf", "#5fae4a", 0.8),
    )


def glass_bulb(m, cx, cy, z0, r0, r1, h, rings=True):
    """A see-through glass frustum (the hourglass wall), with a few bright rim rings so it reads as glass."""
    G = Batch("hg_glass")
    G.cone((cx, cy, z0), r0, r1, h, m["glass"], sides=64)
    G.build(shadows=False)
    if rings:
        R = Batch("hg_rims")
        for f in (0.06, 0.35, 0.7):
            r = r0 + (r1 - r0) * f
            z = z0 + h * f
            for k in range(64):
                a = 2 * math.pi * (k + 0.5) / 64
                seg = 2 * math.pi * r / 64
                R.box((cx + r * math.cos(a), cy + r * math.sin(a), z), (seg * 1.02, 0.25, 0.25), m["rim"],
                      yaw=math.degrees(a) + 90)
        R.build(shadows=False)


def stream(m, cx, cy, z0, z1, r=2.4):
    """The falling sand column: a glowing outer sheath + a textured core, with clumps along it."""
    B = Batch("hg_stream")
    B.cone((cx, cy, z0), r, r * 0.85, z1 - z0, m["stream"], sides=18)
    B.build(shadows=False)
    C = Batch("hg_stream_core")
    C.cone((cx, cy, z0), r * 1.08, r * 0.92, z1 - z0, m["stream_core"], sides=14)
    C.build()


def hut(B, m, x, y, yaw, rng, buried=1.2):
    """A Bottom Town shack: plank walls, tin roof, a cloth door, sand drifted up one side."""
    w, d, h = rng.uniform(6, 8), rng.uniform(5, 6.5), rng.uniform(4.5, 5.5)
    B.box((x, y, h / 2), (w, d, h), m["plank"], yaw=yaw)
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    for k in range(-2, 3):
        ox = k * w / 5
        B.box((x + ox * c - (d / 2 + 0.05) * s, y + ox * s + (d / 2 + 0.05) * c, h / 2), (0.15, 0.1, h), m["plank2"],
              yaw=yaw)
    B.box((x, y, h + 0.25), (w + 1.2, d + 1.2, 0.5), m["tin"], yaw=yaw)
    B.box((x - (d / 2 + 0.12) * s, y + (d / 2 + 0.12) * c, 1.6), (1.8, 0.1, 3.2), m["cloth"], yaw=yaw)
    B.box((x + 1.9 * c - (d / 2 + 0.12) * s, y + 1.9 * s + (d / 2 + 0.12) * c, 3.0), (1.1, 0.1, 1.0), m["window"],
          yaw=yaw)
    if buried:
        B.cone((x + (w / 2) * c, y + (w / 2) * s, 0), buried * 3.2, 0.3, buried * 3.0, m["sand"], sides=12)


def mansion(B, m, x, y, yaw):
    """A Top Town house: white walls, gold roof, columns, lit windows."""
    w, d, h = 10.0, 8.0, 7.0
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    B.box((x, y, h / 2), (w, d, h), m["white"], yaw=yaw)
    B.box((x, y, h + 0.4), (w + 1.2, d + 1.2, 0.8), m["gold"], yaw=yaw)
    B.box((x, y, h + 1.6), (w - 2, d - 2, 1.6), m["gold2"], yaw=yaw)
    fx, fy = -(d / 2 + 0.4) * s, (d / 2 + 0.4) * c
    for k in (-3.5, -1.2, 1.2, 3.5):
        B.box((x + k * c + fx, y + k * s + fy, h / 2), (0.7, 0.7, h), m["white"], yaw=yaw)
    for k in (-2.4, 2.4):
        B.box((x + k * c + fx * 0.95, y + k * s + fy * 0.95, 4.2), (1.6, 0.1, 2.0), m["window"], yaw=yaw)
    B.box((x + fx * 0.95, y + fy * 0.95, 1.6), (2.0, 0.1, 3.2), m["gold2"], yaw=yaw)


def dunes(B, m, rng, n, r0, r1, cx=0.0, cy=0.0, keep=None):
    for k in range(n):
        a = rng.uniform(0, 2 * math.pi)
        r = rng.uniform(r0, r1)
        x, y = cx + math.cos(a) * r, cy + math.sin(a) * r
        if keep and keep(x, y):
            continue
        B.cone((x, y, 0), rng.uniform(6, 16), rng.uniform(0.5, 2), rng.uniform(1.0, 3.5), m["sand"], sides=14,
               rot=rng.uniform(0, 1))


def prop(name, pos, yaw=0.0, scale=1.0):
    root = PL.build(name)
    root.location = pos
    root.rotation_euler = (0, 0, math.radians(yaw))
    root.scale = (scale, scale, scale)
    return root
