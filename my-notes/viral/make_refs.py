"""Reference boards: the best example shots from the 17 viral videos, grouped by KIND of shot.

The AI looks at these boards before planning shots (make-town-video skill, step "shot plan"), so it can copy
how the hits frame a face, a sign, a town, a hit, a night scene... Each board = 10-12 real frames with a label.

    python my-notes/viral/make_refs.py "<folder with the example .mp4s>"
-> my-notes/viral/refs/<board>.jpg   (and REFS.md explains what to learn from each board)

Add a frame: put (video id, second, short label) in the right list below and run it again.
"""
import os, sys, glob, subprocess, json
import numpy as np
import cv2

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "refs")
TW, TH = 216, 384

BOARDS = {
    "01_faces_closeup": [
        ("ZN8x1fFJ8", 6.4, "XCU face+object fills frame"), ("ZN8xDQbtD", 27.2, "angry CU, face fills"),
        ("ZN8xDQbtD", 67.4, "shock CU"), ("ZN89vREmF", 199.6, "evil grin XCU"),
        ("ZN8xB7V4v", 65.6, "crying decal CU"), ("ZN8x1HadU", 50.7, "sweat + fear"),
        ("ZN89pxwaM", 35.2, "sleepy CU"), ("ZN8x1fFJ8", 53.8, "tears CU"),
        ("ZN8xDQbtD", 117.9, "sad CU + blush"), ("ZN89vREmF", 410.4, "XCU eyes"),
    ],
    "02_rules_signs_text": [
        ("ZN89vAkB2", 7.5, "TOWN RULE sign, whole"), ("ZN89vAkB2", 21.8, "rule book insert"),
        ("ZN89vAkB2", 22.8, "page: rule list"), ("ZN8x1HadU", 17.9, "overlay 1 MINUTE"),
        ("ZN8x1HadU", 23.7, "message on floor"), ("ZN8x1HadU", 35.0, "FLOOR 99 + counter"),
        ("ZN8x1fFJ8", 30.1, "calendar X days"), ("ZN8xDQbtD", 3.5, "label tags over heads"),
        ("ZN8xDQbtD", 95.6, "BATTLE DAY card"), ("ZN8xDPPuv", 85.6, "billboard = belief"),
        ("ZN89vREmF", 130.6, "calendar insert"), ("ZN89vREmF", 186.5, "TV news screen"),
    ],
    "03_inserts_objects": [
        ("ZN89pxwaM", 5.2, "clock = time"), ("ZN89pxwaM", 32.2, "pile of 1000"),
        ("ZN8x1fFJ8", 11.0, "pyramid of apples"), ("ZN8x1HadU", 137.0, "egg in pan"),
        ("ZN8x1HadU", 102.2, "mountain of cans"), ("ZN89vREmF", 208.4, "the button"),
        ("ZN8xB7V4v", 23.2, "height marker = rule"), ("ZN8xB7V4v", 162.0, "WANTED poster"),
        ("ZN8x1fFJ8", 38.3, "clock 8 o'clock"), ("ZN89vREmF", 25.8, "note on paper"),
    ],
    "04_wide_world_scale": [
        ("ZN89pxwaM", 40.1, "street full of extras"), ("ZN89pxwaM", 47.8, "street to horizon"),
        ("ZN89pxwaM", 62.4, "disaster wide"), ("ZN89pxwaM", 66.9, "town on giant thing"),
        ("ZN8x1fFJ8", 61.4, "aerial flood"), ("ZN8x1fFJ8", 15.4, "room buried"),
        ("ZN89vM1db", 2.0, "whole world from above"), ("ZN89vM1db", 54.5, "top-down ring"),
        ("ZN8xDPPuv", 88.2, "night city lights"), ("ZN8xB7V4v", 46.8, "busy market"),
        ("ZN8xDQbtD", 77.8, "town hall square"), ("ZN8x1HadU", 0.3, "frame 1: top-down"),
    ],
    "05_medium_action": [
        ("ZN8xDQbtD", 3.5, "power in hand"), ("ZN8xB7V4v", 4.3, "class intro + glow"),
        ("ZN8xB7V4v", 33.0, "fire from hand"), ("ZN8x1HadU", 58.6, "doing the thing"),
        ("ZN8x1fFJ8", 12.2, "pushing a cart"), ("ZN89pxwaM", 45.6, "arms up, in the place"),
        ("ZN89vAkB2", 1.1, "rule effect + pop text"), ("ZN8xDPPuv", 104.5, "aura effect"),
        ("ZN8xDQbtD", 101.6, "hit with effect"), ("ZN89vM1db", 53.0, "climbing"),
    ],
    "06_angles": [
        ("ZN8xDQbtD", 46.8, "low angle villain"), ("ZN89vREmF", 39.2, "villain + logo, low"),
        ("ZN8x1HadU", 9.2, "looking down a shaft"), ("ZN8x1HadU", 10.4, "top-down shaft"),
        ("ZN89vREmF", 87.5, "over the shoulder"), ("ZN8xB7V4v", 74.6, "through bars"),
        ("ZN89pxwaM", 39.6, "ground level crowd"), ("ZN89vM1db", 50.0, "tilt up tall thing"),
        ("ZN8x1HadU", 61.4, "high angle, small hero"), ("ZN89vREmF", 27.8, "from behind into crowd"),
    ],
    "07_light_mood": [
        ("ZN8xB7V4v", 91.5, "campfire warm"), ("ZN8xB7V4v", 126.0, "night forest glow"),
        ("ZN89vREmF", 413.0, "fire orange"), ("ZN8x1HadU", 87.5, "yellow eerie"),
        ("ZN89pxwaM", 20.8, "golden sunset street"), ("ZN89pxwaM", 14.4, "night + warm lamps"),
        ("ZN8xDQbtD", 80.4, "night village windows"), ("ZN8xDPPuv", 36.5, "blue night city"),
        ("ZN89vREmF", 423.0, "danger: one red light"), ("ZN8x1fFJ8", 47.9, "cozy room"),
    ],
    "08_graphic_extras": [
        ("ZN89vAkB2", 2.0, "BONK! comic text"), ("ZN89vAkB2", 8.0, "word bubbles"),
        ("ZN89vAkB2", 20.0, "? marks"), ("ZN8x1fFJ8", 34.8, "heart eyes"),
        ("ZN8x1fFJ8", 54.2, "tear drops"), ("ZN8xDQbtD", 8.0, "hearts + tag"),
        ("ZN8x1HadU", 142.0, "speech bubble"), ("ZN8xDQbtD", 17.0, "? tag = no power"),
        ("ZN8xDQbtD", 29.8, "GOLD EYES tag"), ("ZN8xB7V4v", 64.4, "tear on cheek"),
    ],
}


def find_videos(folder):
    v = {}
    for p in glob.glob(os.path.join(folder, "*.mp4")):
        i = p.find("[tt")
        if i >= 0:
            v[p[i + 3:p.find("]", i)]] = p
    return v


def frame(path, t):
    p = subprocess.run(["ffmpeg", "-v", "error", "-ss", "%.2f" % t, "-i", path, "-frames:v", "1",
                        "-vf", "scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d" % (TW, TH, TW, TH),
                        "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True)
    if len(p.stdout) < TW * TH * 3:
        return np.zeros((TH, TW, 3), np.uint8)
    return np.frombuffer(p.stdout[:TW * TH * 3], np.uint8).reshape(TH, TW, 3).copy()


def duration(path):
    p = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", path],
                       capture_output=True, text=True)
    return float(json.loads(p.stdout)["format"]["duration"])


def label(im, text):
    cv2.rectangle(im, (0, 0), (TW, 18), (0, 0, 0), -1)
    cv2.putText(im, text[:34], (3, 13), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (0, 255, 255), 1, cv2.LINE_AA)
    return im


def board(name, tiles):
    while len(tiles) % 5:
        tiles.append(np.zeros((TH, TW, 3), np.uint8))
    rows = [np.hstack(tiles[k:k + 5]) for k in range(0, len(tiles), 5)]
    cv2.imwrite(os.path.join(OUT, name + ".jpg"), np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 82])


if __name__ == "__main__":
    vids = find_videos(sys.argv[1])
    os.makedirs(OUT, exist_ok=True)
    for name, items in BOARDS.items():
        board(name, [label(frame(vids[v], t), lab) for v, t, lab in items if v in vids])
        print(name)
    ids = sorted(vids)
    board("09_first_frames", [label(frame(vids[i], 0.15), "FIRST " + i[-5:]) for i in ids])
    board("10_last_frames", [label(frame(vids[i], duration(vids[i]) - 0.4), "LAST " + i[-5:]) for i in ids])
    print("first/last done")
