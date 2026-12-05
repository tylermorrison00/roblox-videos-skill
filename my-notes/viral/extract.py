"""One-time research extract for the viral example videos.
For every video: transcript (ffmpeg whisper), shot-cut times, frame sheets (1 frame / 2 s), basic info.
Usage: python my-notes/viral/extract.py "<folder with videos>"
"""
import os, re, sys, json, shutil, subprocess
from concurrent.futures import ThreadPoolExecutor

SRC = sys.argv[1]
OUT = os.path.dirname(os.path.abspath(__file__))
MODEL = r"C:\Users\talha\Claude\podcast-clips\ggml-base.en.bin"

def run(a, cwd=None):
    return subprocess.run(a, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")

def one(name):
    m = re.search(r"\[tt(\w+)\]", name)
    vid = m.group(1) if m else name[:12]
    d = os.path.join(OUT, vid); os.makedirs(d, exist_ok=True)
    src = os.path.join(SRC, name)
    shutil.copy(MODEL, os.path.join(d, "m.bin")) if not os.path.exists(os.path.join(d, "m.bin")) else None
    # info
    p = run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=width,height,r_frame_rate",
             "-of", "json", src])
    info = json.loads(p.stdout); dur = float(info["format"]["duration"])
    # transcript (text + srt with times)
    shutil.copy(src, os.path.join(d, "v.mp4"))
    for fmt, f in (("srt", "transcript.srt"), ("text", "transcript.txt")):
        run(["ffmpeg", "-v", "error", "-y", "-i", "v.mp4", "-vn", "-af",
             f"aresample=16000,whisper=model=m.bin:language=en:use_gpu=false:queue=30:destination={f}:format={fmt}",
             "-f", "null", "-"], cwd=d)
    # shot cuts
    e = run(["ffmpeg", "-hide_banner", "-i", "v.mp4", "-vf", "select='gt(scene,0.25)',showinfo", "-an", "-f", "null", "-"], cwd=d).stderr
    cuts = [round(float(x), 2) for x in re.findall(r"pts_time:([\d.]+)", e)]
    # frame sheets: 1 frame every 2 s, 8 x 3 per sheet (48 s per sheet)
    run(["ffmpeg", "-v", "error", "-y", "-i", "v.mp4", "-vf",
         "fps=1/2,scale=180:-2,drawtext=text='%{pts\\:hms}':x=4:y=4:fontsize=14:fontcolor=yellow:box=1:boxcolor=black,"
         "tile=8x3", "sheet_%02d.jpg"], cwd=d)
    os.remove(os.path.join(d, "v.mp4")); os.remove(os.path.join(d, "m.bin"))
    meta = {"id": vid, "file": name, "duration": round(dur, 1), "cuts": len(cuts),
            "avg_shot_s": round(dur / (len(cuts) + 1), 2), "cut_times": cuts}
    json.dump(meta, open(os.path.join(d, "info.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return f"{vid} {dur:.0f}s cuts={len(cuts)} avg={meta['avg_shot_s']}"

names = [n for n in os.listdir(SRC) if n.endswith(".mp4")]
with ThreadPoolExecutor(4) as ex:
    for r in ex.map(one, names): print(r, flush=True)
