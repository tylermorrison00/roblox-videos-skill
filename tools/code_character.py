"""Make a new character with code only (no Roblox install, no API key).

The R6 body shape is the same for every character, so it is copied from a bundled character's avatar.json.
The clothes are painted with rbx/outfit.py (solid colours in the house style), the hair/hat comes from any
bundled character, and the skin colour is yours.

    python tools/code_character.py brick --hair-from jax --skin "#C68A5E" \
        --top hoodie:#C2410C --bottom jeans:#374151 --shoes "#F8FAFC" --height 1.0 --role "the hero"

top styles:    sweater, hoodie, tee, stripes, jacket, shirt_tie, suit, dress, santa   (style:#colour[:#trim])
bottom styles: jeans, slacks, shorts, skirt                                          (style:#colour)
--bald leaves the hair off. The character lands in assets/avatars_classic/<name>/ like any other.
"""
import argparse
import json
import os
import shutil
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
BUILT = os.path.join(ROOT, "assets", "avatars_classic")
SPECS = os.path.join(ROOT, "avatars_classic")
MESH_OF = {"torso": "Torso", "leftarm": "Left Arm", "rightarm": "Right Arm", "leftleg": "Left Leg", "rightleg": "Right Leg"}


def paint(body_parts, outfit_spec):
    """rbx.outfit.paint_atlas, fed with the body meshes stored in a bundled avatar.json."""
    from rbx import outfit
    tmp = tempfile.mkdtemp()
    os.makedirs(os.path.join(tmp, "avatar", "meshes"))
    for f in MESH_OF:
        open(os.path.join(tmp, "avatar", "meshes", f + ".mesh"), "wb").write(f.encode())
    outfit.roblox_content_dir = lambda: tmp
    outfit.parse_mesh = lambda data: body_parts[MESH_OF[data.decode()]]
    try:
        return outfit.paint_atlas(outfit_spec, scale=2)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def piece(s):
    bits = s.split(":")
    d = {"style": bits[0], "color": bits[1] if len(bits) > 1 else "#3B82F6"}
    if len(bits) > 2:
        d["trim"] = bits[2]
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("--body-from", default="red", help="bundled character whose body shape is copied")
    ap.add_argument("--hair-from", help="bundled character whose hair/hats are copied")
    ap.add_argument("--bald", action="store_true")
    ap.add_argument("--skin", default="#F5CDB0")
    ap.add_argument("--top", default="hoodie:#3B82F6")
    ap.add_argument("--bottom", default="jeans:#374151")
    ap.add_argument("--shoes", default="#F2F2F2")
    ap.add_argument("--sleeves", choices=["long", "short"])
    ap.add_argument("--tie")
    ap.add_argument("--height", type=float, default=1.0)
    ap.add_argument("--role", default="")
    a = ap.parse_args()

    src = json.load(open(os.path.join(BUILT, a.body_from, "avatar.json")))
    top, bottom = piece(a.top), piece(a.bottom)
    if a.sleeves:
        top["sleeves"] = a.sleeves
    if a.tie:
        top["tie"] = a.tie
    bottom["shoes"] = a.shoes
    spec = dict(skin=a.skin, top=top, bottom=bottom)

    out = os.path.join(BUILT, a.name)
    os.makedirs(out, exist_ok=True)
    paint(src["parts"], spec).save(os.path.join(out, "body.png"))
    shutil.copy(os.path.join(BUILT, a.body_from, "face.png"), os.path.join(out, "face.png"))

    parts = src["parts"]
    s = a.skin.lstrip("#")
    parts["Head"]["color"] = [int(s[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
    acc = []
    if a.hair_from and not a.bald:
        donor = os.path.join(BUILT, a.hair_from)
        acc = json.load(open(os.path.join(donor, "avatar.json")))["accessories"]
        for x in acc:
            if x.get("texture"):
                shutil.copy(os.path.join(donor, x["texture"]), os.path.join(out, x["texture"]))
    json.dump(dict(name=a.name, rig="R6", height=a.height, parts=parts, accessories=acc),
              open(os.path.join(out, "avatar.json"), "w"))

    sk = "#" + s.upper()
    json.dump(dict(name=a.name, role=a.role, height=a.height, made_with="tools/code_character.py",
                   body_colors={k: sk for k in ("head", "torso", "left_arm", "right_arm", "left_leg", "right_leg")},
                   face="assets/generated/faces_classic/neutral.png", hair_from=a.hair_from, outfit=spec),
              open(os.path.join(SPECS, a.name + ".json"), "w"), indent=2)
    print("made %s -> %s" % (a.name, out))


if __name__ == "__main__":
    main()
