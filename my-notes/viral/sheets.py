"""Frame sheets for each example video: 1 frame every 2 s, 8 x 3 per sheet (48 s per sheet), time stamped.
Usage: python sheets.py "<folder with videos>" [id ...]"""
import os, re, sys, subprocess
from concurrent.futures import ThreadPoolExecutor
SRC = sys.argv[1]; OUT = os.path.dirname(os.path.abspath(__file__)); ONLY = sys.argv[2:]
FONT = "C\\:/Windows/Fonts/arialbd.ttf"

def one(name):
    vid = re.search(r"\[tt(\w+)\]", name).group(1)
    if ONLY and vid not in ONLY: return None
    d = os.path.join(OUT, vid); os.makedirs(d, exist_ok=True)
    vf = (f"fps=1/2,scale=180:-2,drawtext=fontfile='{FONT}':text='%{{pts\\:hms}}':x=4:y=4:fontsize=16:"
          "fontcolor=yellow:box=1:boxcolor=black@0.7,tile=8x3")
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(SRC, name), "-vf", vf,
                        os.path.join(d, "sheet_%02d.jpg")], capture_output=True, text=True)
    return f"{vid} {r.returncode} {r.stderr[-300:]}"

names = [n for n in os.listdir(SRC) if n.endswith(".mp4")]
with ThreadPoolExecutor(3) as ex:
    for r in ex.map(one, names):
        if r: print(r, flush=True)
