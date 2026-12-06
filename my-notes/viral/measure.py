"""Deep measurement of the viral example videos (and our own videos, for comparison).

For every video it measures, per shot and overall:
  - shot lengths (spread, not just the average)
  - camera motion inside each shot: zoom in/out, pan, tilt, roll, shake, how fast (optical flow)
  - transitions at each cut: hard cut, flash (white), dip to black, crossfade
  - picture: brightness, contrast, colour saturation, warm/cool, how much moves inside the frame
  - voice: words per second, pauses between sentences, words per sentence (from the transcript)
  - sound: loudness overall, how loud the background (music/sfx) is in the gaps between words
It also writes one picture per shot (shots_NN.jpg) so a person (or Claude) can judge shot size and angle.

Usage:
  python my-notes/viral/measure.py "<video folder>"          all example videos -> my-notes/viral/<id>/measure.json
  python my-notes/viral/measure.py --one <video.mp4> <outdir>  one video (e.g. our own out.mp4)
Then: python my-notes/viral/measure.py --summary             -> my-notes/viral/MEASURE_SUMMARY.json
"""
import os, re, sys, json, glob, subprocess
import numpy as np
import cv2
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
W = 270  # analysis width


def run(a):
    return subprocess.run(a, capture_output=True, text=True, encoding="utf-8", errors="replace")


def cuts_of(src):
    e = run(["ffmpeg", "-hide_banner", "-i", src, "-vf", "select='gt(scene,0.25)',showinfo", "-an", "-f", "null", "-"]).stderr
    return [round(float(x), 3) for x in re.findall(r"pts_time:([\d.]+)", e)]


def read_frames(src, fps=10):
    cap = cv2.VideoCapture(src)
    vfps = cap.get(cv2.CAP_PROP_FPS) or 30
    step = max(1, int(round(vfps / fps)))
    frames, times, i = [], [], 0
    while True:
        ok = cap.grab()
        if not ok:
            break
        if i % step == 0:
            ok, f = cap.retrieve()
            if ok:
                h = int(f.shape[0] * W / f.shape[1])
                frames.append(cv2.resize(f, (W, h), interpolation=cv2.INTER_AREA))
                times.append(i / vfps)
        i += 1
    return frames, np.array(times), vfps


def motion(a, b):
    """camera move from frame a to b: (scale, tx, ty, rot) as fractions of width, or None"""
    ga, gb = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), cv2.cvtColor(b, cv2.COLOR_BGR2GRAY)
    p = cv2.goodFeaturesToTrack(ga, 300, 0.01, 6)
    if p is None or len(p) < 12:
        return None
    q, st, _ = cv2.calcOpticalFlowPyrLK(ga, gb, p, None)
    ok = st.ravel() == 1
    if ok.sum() < 12:
        return None
    M, inl = cv2.estimateAffinePartial2D(p[ok], q[ok], method=cv2.RANSAC, ransacReprojThreshold=2.0)
    if M is None:
        return None
    s = float(np.hypot(M[0, 0], M[1, 0]))
    rot = float(np.degrees(np.arctan2(M[1, 0], M[0, 0])))
    # residual = motion inside the frame not explained by the camera (people moving)
    pred = cv2.transform(p[ok], M)
    resid = float(np.median(np.linalg.norm(pred - q[ok], axis=2))) / W
    return s, M[0, 2] / W, M[1, 2] / W, rot, resid


def shot_stats(frames, times, t0, t1):
    idx = [i for i, t in enumerate(times) if t0 + 0.05 <= t < t1 - 0.05]
    if len(idx) < 3:
        return None
    S, X, Y, R, res, dxs = 1.0, 0.0, 0.0, 0.0, [], []
    for i, j in zip(idx, idx[1:]):
        m = motion(frames[i], frames[j])
        if m is None:
            continue
        s, tx, ty, r, rs = m
        S *= s; X += tx; Y += ty; R += r; res.append(rs); dxs.append((tx, ty))
    dur = t1 - t0
    d = np.array(dxs) if dxs else np.zeros((1, 2))
    # shake = jitter of the per-step move around its smooth mean
    shake = float(np.std(d - d.mean(axis=0), axis=0).sum()) if len(d) > 2 else 0.0
    mid = frames[idx[len(idx) // 2]]
    hsv = cv2.cvtColor(mid, cv2.COLOR_BGR2HSV)
    lab = cv2.cvtColor(mid, cv2.COLOR_BGR2LAB)
    g = cv2.cvtColor(mid, cv2.COLOR_BGR2GRAY)
    return {
        "t0": round(t0, 2), "dur": round(dur, 2),
        "zoom": round(S, 3), "zoom_per_s": round(S ** (1 / max(dur, 0.1)), 3),
        "pan_x": round(X, 3), "pan_y": round(Y, 3), "roll_deg": round(R, 2),
        "shake": round(shake, 4), "inner_motion": round(float(np.median(res)) if res else 0, 4),
        "bright": round(float(g.mean()) / 255, 3), "contrast": round(float(g.std()) / 255, 3),
        "sat": round(float(hsv[..., 1].mean()) / 255, 3),
        "warm": round(float(lab[..., 2].mean() - 128) / 128, 3),
        "_mid": idx[len(idx) // 2],
    }


def move_kind(s):
    z, px, py = s["zoom"], s["pan_x"], s["pan_y"]
    kinds = []
    if z > 1.04: kinds.append("push_in")
    elif z < 0.96: kinds.append("pull_out")
    if abs(px) > 0.08: kinds.append("pan")
    if abs(py) > 0.08: kinds.append("tilt")
    if abs(s["roll_deg"]) > 3: kinds.append("roll")
    if s["shake"] > 0.004: kinds.append("shake")
    return "+".join(kinds) or "still"


def transition(frames, times, t):
    """what happens around a cut: flash / black / crossfade / hard"""
    i = int(np.searchsorted(times, t))
    win = [frames[k] for k in range(max(0, i - 3), min(len(frames), i + 3))]
    br = [float(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).mean()) for f in win]
    if max(br) > 225: return "flash"
    if min(br) < 18: return "black"
    # crossfade: frame just before the cut is a blend (diff to both sides is smaller than a hard cut)
    if 2 <= i < len(frames) - 1:
        a, m, b = (frames[i - 2].astype(int), frames[i - 1].astype(int), frames[i].astype(int))
        dab = np.abs(a - b).mean()
        if dab > 20 and np.abs(a - m).mean() > 0.3 * dab and np.abs(m - b).mean() > 0.3 * dab:
            return "crossfade"
    return "hard"


def voice_stats(srt):
    if not os.path.exists(srt):
        return None
    txt = open(srt, encoding="utf-8", errors="replace").read()
    segs = []
    for m in re.finditer(r"(\d+):(\d+):(\d+)[,.](\d+) --> (\d+):(\d+):(\d+)[,.](\d+)\s*\n(.+?)(?:\n\n|\Z)", txt, re.S):
        g = m.groups()
        a = int(g[0]) * 3600 + int(g[1]) * 60 + int(g[2]) + int(g[3]) / 1000
        b = int(g[4]) * 3600 + int(g[5]) * 60 + int(g[6]) + int(g[7]) / 1000
        segs.append((a, b, g[8].strip()))
    if not segs:
        return None
    words = sum(len(s[2].split()) for s in segs)
    talk = sum(b - a for a, b, _ in segs)
    span = segs[-1][1] - segs[0][0]
    gaps = [segs[k + 1][0] - segs[k][1] for k in range(len(segs) - 1)]
    full = " ".join(s[2] for s in segs)
    sents = [s for s in re.split(r"[.!?…]+", full) if s.strip()]
    wl = [len(s.split()) for s in sents]
    return {
        "words": words, "wps_overall": round(words / span, 2), "wps_while_talking": round(words / max(talk, 1), 2),
        "pause_mean": round(float(np.mean(gaps)), 2) if gaps else 0,
        "pauses_over_0_4s": sum(1 for g in gaps if g > 0.4),
        "first_word_at": round(segs[0][0], 2),
        "sentence_words_mean": round(float(np.mean(wl)), 1), "sentence_words_median": float(np.median(wl)),
        "sentences_1_to_4_words_pct": round(100 * sum(1 for w in wl if w <= 4) / len(wl), 1),
        "sentences": len(wl),
    }


def sound_stats(src, srt):
    e = run(["ffmpeg", "-hide_banner", "-i", src, "-af", "ebur128", "-f", "null", "-"]).stderr
    I = re.findall(r"I:\s+(-?[\d.]+) LUFS", e)
    LRA = re.findall(r"LRA:\s+([\d.]+) LU", e)
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", "8000", "-f", "s16le", "-"], capture_output=True)
    a = np.frombuffer(p.stdout, np.int16).astype(np.float32) / 32768
    win = 800  # 0.1 s
    n = len(a) // win
    rms = 20 * np.log10(np.sqrt((a[: n * win].reshape(n, win) ** 2).mean(1)) + 1e-6)
    out = {"lufs": float(I[-1]) if I else None, "lra": float(LRA[-1]) if LRA else None,
           "rms_p90_db": round(float(np.percentile(rms, 90)), 1)}
    # background level = sound in gaps between words (music + sfx + ambience)
    if srt and os.path.exists(srt):
        txt = open(srt, encoding="utf-8", errors="replace").read()
        tt = re.findall(r"(\d+):(\d+):(\d+)[,.](\d+) --> (\d+):(\d+):(\d+)[,.](\d+)", txt)
        speech = np.zeros(n, bool)
        for g in tt:
            s0 = int(g[0]) * 3600 + int(g[1]) * 60 + int(g[2]) + int(g[3]) / 1000
            s1 = int(g[4]) * 3600 + int(g[5]) * 60 + int(g[6]) + int(g[7]) / 1000
            speech[int(s0 * 10): int(s1 * 10) + 1] = True
        if (~speech).sum() > 10 and speech.sum() > 10:
            out["speech_db"] = round(float(np.median(rms[speech[:n]])), 1)
            out["gap_db"] = round(float(np.median(rms[~speech[:n]])), 1)
            out["bed_below_voice_db"] = round(out["speech_db"] - out["gap_db"], 1)
    return out


def shot_sheet(frames, shots, outdir):
    """one picture per shot, 5 x 4 per sheet, labelled with time, length and camera move"""
    tiles = []
    for s in shots:
        f = frames[s["_mid"]].copy()
        f = cv2.resize(f, (180, int(f.shape[0] * 180 / f.shape[1])))
        lab = f"{s['t0']:.1f}s {s['dur']:.1f}s {s['move']}"
        cv2.rectangle(f, (0, 0), (180, 14), (0, 0, 0), -1)
        cv2.putText(f, lab, (2, 11), cv2.FONT_HERSHEY_SIMPLEX, 0.33, (0, 255, 255), 1, cv2.LINE_AA)
        tiles.append(f)
    if not tiles:
        return
    h = max(t.shape[0] for t in tiles)
    tiles = [cv2.copyMakeBorder(t, 0, h - t.shape[0], 0, 0, cv2.BORDER_CONSTANT) for t in tiles]
    per = 20
    for k in range(0, len(tiles), per):
        grp = tiles[k: k + per] + [np.zeros_like(tiles[0])] * (per - len(tiles[k: k + per]))
        rows = [np.hstack(grp[r * 5:(r + 1) * 5]) for r in range(4)]
        cv2.imwrite(os.path.join(outdir, f"shots_{k // per + 1:02d}.jpg"), np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 80])


def measure(src, outdir, cut_times=None):
    os.makedirs(outdir, exist_ok=True)
    frames, times, vfps = read_frames(src)
    dur = float(times[-1]) if len(times) else 0
    cuts = cut_times if cut_times is not None else cuts_of(src)
    bounds = [0.0] + [c for c in cuts if 0.2 < c < dur - 0.2] + [dur]
    shots = []
    for a, b in zip(bounds, bounds[1:]):
        s = shot_stats(frames, times, a, b)
        if s:
            s["move"] = move_kind(s)
            shots.append(s)
    trans = [transition(frames, times, c) for c in bounds[1:-1]]
    srt = os.path.join(outdir, "transcript.srt")
    lens = np.array([b - a for a, b in zip(bounds, bounds[1:])])
    kinds = {}
    for s in shots:
        for k in s["move"].split("+"):
            kinds[k] = kinds.get(k, 0) + 1
    res = {
        "src": os.path.basename(src), "duration": round(dur, 1), "shots": len(lens),
        "shot_len": {"mean": round(float(lens.mean()), 2), "median": round(float(np.median(lens)), 2),
                     "p10": round(float(np.percentile(lens, 10)), 2), "p90": round(float(np.percentile(lens, 90)), 2),
                     "under_1s_pct": round(100 * float((lens < 1).mean()), 1),
                     "over_3s_pct": round(100 * float((lens > 3).mean()), 1)},
        "camera_moves_pct": {k: round(100 * v / max(len(shots), 1), 1) for k, v in sorted(kinds.items(), key=lambda x: -x[1])},
        "zoom_per_shot_median": round(float(np.median([s["zoom"] for s in shots])), 3) if shots else None,
        "push_in_strength_median": round(float(np.median([s["zoom"] for s in shots if s["zoom"] > 1.04] or [1])), 3),
        "inner_motion_median": round(float(np.median([s["inner_motion"] for s in shots])), 4) if shots else None,
        "transitions_pct": {k: round(100 * trans.count(k) / max(len(trans), 1), 1) for k in set(trans)},
        "picture": {k: round(float(np.median([s[k] for s in shots])), 3) for k in ("bright", "contrast", "sat", "warm")} if shots else {},
        "voice": voice_stats(srt),
        "sound": sound_stats(src, srt),
        "per_shot": [{k: v for k, v in s.items() if k != "_mid"} for s in shots],
    }
    shot_sheet(frames, shots, outdir)
    json.dump(res, open(os.path.join(outdir, "measure.json"), "w"), indent=1)
    return f"{res['src'][:40]}: {res['shots']} shots, moves {res['camera_moves_pct']}"


def one_example(path):
    m = re.search(r"\[tt(\w+)\]", os.path.basename(path))
    vid = m.group(1)
    d = os.path.join(HERE, vid)
    info = json.load(open(os.path.join(d, "info.json"), encoding="utf-8"))
    return measure(path, d, info["cut_times"])


def summary():
    rows = {}
    for f in glob.glob(os.path.join(HERE, "*", "measure.json")):
        r = json.load(open(f))
        r.pop("per_shot", None)
        rows[os.path.basename(os.path.dirname(f))] = r
    json.dump(rows, open(os.path.join(HERE, "MEASURE_SUMMARY.json"), "w"), indent=1)
    print(json.dumps(rows, indent=1)[:200])


if __name__ == "__main__":
    if sys.argv[1] == "--summary":
        summary()
    elif sys.argv[1] == "--one":
        print(measure(sys.argv[2], sys.argv[3]))
    else:
        vids = sorted(glob.glob(os.path.join(sys.argv[1], "*.mp4")))
        with ProcessPoolExecutor(4) as ex:
            for line in ex.map(one_example, vids):
                print(line, flush=True)
