"""Second, deeper measurement pass (2026-12-06): everything measure.py did not cover.

Per video -> my-notes/viral/<id>/measure2.json:
  format     resolution, fps
  sound      music/sfx layer level under the voice (low <150 Hz and high >5 kHz energy vs the voice band),
             sound effects per minute (sharp hits), silences (drops > 12 dB for >= 0.25 s) per minute,
             narrator pitch (Hz, low = deep male voice), pitch range (how much the voice goes up and down = acting),
             voice loudness steadiness
  picture    sharpness (motion blur / soft look), background blur (depth of field: centre vs edges sharpness),
             white flashes per minute, big brightness/colour changes per minute (mood/light changes)
  captions   where the caption sits (height on screen), its size, how often it is yellow/red (key words),
             how many frames have a caption, pop-in (does it grow when it appears)
  bookends   first frame and last frame pictures (first_last.jpg) and whether the end loops back to the start
Then: python my-notes/viral/measure2.py --sheet -> my-notes/viral/FIRST_FRAMES.jpg (all first frames side by side)

Usage: python my-notes/viral/measure2.py "<video folder>"   |   --one <video.mp4> <outdir>   |   --sheet
"""
import os, re, sys, json, glob, subprocess
import numpy as np
import cv2
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))


def audio(src, sr=16000):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"],
                       capture_output=True)
    return np.frombuffer(p.stdout, np.int16).astype(np.float32) / 32768, sr


def pitch_track(a, sr, hop=0.02, win=0.04):
    """very simple autocorrelation pitch (70-400 Hz) on loud frames"""
    n, h = int(win * sr), int(hop * sr)
    out = []
    lo, hi = int(sr / 400), int(sr / 70)
    for s in range(0, len(a) - n, h):
        f = a[s:s + n]
        if np.sqrt((f ** 2).mean()) < 0.02:
            continue
        f = f - f.mean()
        ac = np.correlate(f, f, "full")[n - 1:]
        if ac[0] <= 0:
            continue
        k = lo + int(np.argmax(ac[lo:hi]))
        if ac[k] / ac[0] > 0.45:
            out.append(sr / k)
    return np.array(out)


def sound(src):
    a, sr = audio(src)
    if len(a) < sr:
        return {}
    hop = 512
    nfft = 1024
    frames = np.lib.stride_tricks.sliding_window_view(a, nfft)[::hop] * np.hanning(nfft)
    S = np.abs(np.fft.rfft(frames, axis=1)) ** 2
    fq = np.fft.rfftfreq(nfft, 1 / sr)
    band = lambda lo, hi: S[:, (fq >= lo) & (fq < hi)].sum(1) + 1e-10
    voice = 10 * np.log10(band(300, 3400))
    low = 10 * np.log10(band(30, 150))
    high = 10 * np.log10(band(5000, 8000))
    tot = 10 * np.log10(S.sum(1) + 1e-10)
    secs = len(a) / sr
    # sharp hits (sfx): spectral flux peaks above the local median
    flux = np.maximum(0, np.diff(np.log(S + 1e-10), axis=0)).mean(1)
    thr = np.median(flux) + 4 * np.std(flux)
    pk = np.where((flux[1:-1] > thr) & (flux[1:-1] >= flux[:-2]) & (flux[1:-1] >= flux[2:]))[0]
    hits, last = 0, -99
    for i in pk:
        if i - last > int(0.25 * sr / hop):
            hits += 1; last = i
    # silences: total level drops 12 dB under its running median for >= 0.25 s
    med = np.median(tot)
    quiet = tot < med - 12
    sil, run_ = 0, 0
    for q in quiet:
        run_ = run_ + 1 if q else 0
        if run_ == int(0.25 * sr / hop):
            sil += 1
    f0 = pitch_track(a, sr)
    return {
        "music_low_vs_voice_db": round(float(np.median(low - voice)), 1),
        "high_vs_voice_db": round(float(np.median(high - voice)), 1),
        "sfx_hits_per_min": round(hits / secs * 60, 1),
        "silences_per_min": round(sil / secs * 60, 1),
        "voice_pitch_hz": round(float(np.median(f0)), 0) if len(f0) else None,
        "voice_pitch_range_semitones": round(float(12 * np.log2(np.percentile(f0, 90) / np.percentile(f0, 10))), 1) if len(f0) > 20 else None,
        "level_steadiness_db": round(float(np.std(tot[tot > med - 20])), 1),
    }


def caption_box(f):
    """find a big white-with-black-outline caption: returns (centre_y, height, colour) as fractions, or None"""
    h, w = f.shape[:2]
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    v, s = hsv[..., 2], hsv[..., 1]
    white = (v > 235) & (s < 40)
    yellow = (v > 200) & (s > 120) & (hsv[..., 0] > 18) & (hsv[..., 0] < 35)
    red = (v > 150) & (s > 150) & ((hsv[..., 0] < 8) | (hsv[..., 0] > 172))
    dark = v < 40
    darkd = cv2.dilate(dark.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    best = None
    for name, m in (("white", white), ("yellow", yellow), ("red", red)):
        t = (m & darkd).astype(np.uint8)          # bright pixels touching an outline
        rows = t.sum(1)
        if rows.max() < w * 0.04:
            continue
        ys = np.where(rows > w * 0.02)[0]
        if len(ys) < 3:
            continue
        # largest band of rows
        groups = np.split(ys, np.where(np.diff(ys) > 3)[0] + 1)
        g = max(groups, key=lambda g: rows[g].sum())
        score = rows[g].sum()
        if best is None or score > best[3]:
            best = ((g[0] + g[-1]) / 2 / h, (g[-1] - g[0] + 1) / h, name, score)
    return best[:3] if best else None


def picture(src, outdir):
    cap = cv2.VideoCapture(src)
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    W0, H0 = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    step = max(1, int(round(fps / 6)))
    i, sharp, dof, br, col, caps, first, last = 0, [], [], [], [], [], None, None
    capsz = []
    while True:
        ok = cap.grab()
        if not ok:
            break
        if i % step == 0:
            ok, f = cap.retrieve()
            if not ok:
                break
            f = cv2.resize(f, (360, int(f.shape[0] * 360 / f.shape[1])))
            if first is None:
                first = f.copy()
            last = f
            g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
            lap = cv2.Laplacian(g, cv2.CV_64F)
            h, w = g.shape
            c = lap[h // 4: 3 * h // 4, w // 4: 3 * w // 4].var()
            e = np.concatenate([lap[: h // 6].ravel(), lap[-h // 6:].ravel()]).var()
            sharp.append(lap.var()); dof.append(c / (e + 1e-6))
            br.append(g.mean())
            col.append(cv2.cvtColor(f, cv2.COLOR_BGR2LAB)[..., 1:].reshape(-1, 2).mean(0))
            cb = caption_box(f)
            caps.append(cb)
        i += 1
    secs = i / fps
    br = np.array(br); col = np.array(col)
    flashes = int(((br[1:] - br[:-1]) > 60).sum())
    mood = int((np.linalg.norm(np.diff(col, axis=0), axis=1) > 8).sum())
    found = [c for c in caps if c]
    # pop-in: caption height in the first sample of a new caption vs 2 samples later
    pops = []
    for k in range(1, len(caps) - 2):
        if caps[k] and not caps[k - 1] and caps[k + 2]:
            pops.append(caps[k + 2][1] / max(caps[k][1], 1e-3))
    loop = float(np.abs(first.astype(int) - last.astype(int)).mean()) if first is not None else None
    if first is not None:
        cv2.imwrite(os.path.join(outdir, "first_last.jpg"), np.hstack([first, last]))
    return {
        "format": {"w": W0, "h": H0, "fps": round(fps, 2)},
        "sharpness": round(float(np.median(sharp)), 0),
        "background_blur_ratio": round(float(np.median(dof)), 2),
        "flashes_per_min": round(flashes / secs * 60, 1),
        "light_colour_changes_per_min": round(mood / secs * 60, 1),
        "captions": {
            "on_screen_pct": round(100 * len(found) / max(len(caps), 1), 0),
            "centre_y": round(float(np.median([c[0] for c in found])), 2) if found else None,
            "height": round(float(np.median([c[1] for c in found])), 3) if found else None,
            "yellow_pct": round(100 * sum(c[2] == "yellow" for c in found) / max(len(found), 1), 1),
            "red_pct": round(100 * sum(c[2] == "red" for c in found) / max(len(found), 1), 1),
            "pop_in_ratio": round(float(np.median(pops)), 2) if pops else None,
        },
        "end_vs_start_diff": round(loop, 1) if loop is not None else None,
    }


def measure(src, outdir):
    os.makedirs(outdir, exist_ok=True)
    res = {"src": os.path.basename(src), "sound": sound(src), **picture(src, outdir)}
    json.dump(res, open(os.path.join(outdir, "measure2.json"), "w"), indent=1)
    return res["src"][:40]


def one_example(path):
    vid = re.search(r"\[tt(\w+)\]", os.path.basename(path)).group(1)
    return measure(path, os.path.join(HERE, vid))


def sheet():
    tiles = []
    for d in sorted(glob.glob(os.path.join(HERE, "*", "first_last.jpg"))):
        im = cv2.imread(d)
        im = cv2.resize(im, (240, int(im.shape[0] * 240 / im.shape[1])))
        cv2.putText(im, os.path.basename(os.path.dirname(d)), (4, 14), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 255), 1)
        tiles.append(im)
    h = max(t.shape[0] for t in tiles)
    tiles = [cv2.copyMakeBorder(t, 0, h - t.shape[0], 0, 0, cv2.BORDER_CONSTANT) for t in tiles]
    while len(tiles) % 6:
        tiles.append(np.zeros_like(tiles[0]))
    rows = [np.hstack(tiles[k:k + 6]) for k in range(0, len(tiles), 6)]
    cv2.imwrite(os.path.join(HERE, "FIRST_LAST_FRAMES.jpg"), np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 80])


if __name__ == "__main__":
    if sys.argv[1] == "--sheet":
        sheet()
    elif sys.argv[1] == "--one":
        print(measure(sys.argv[2], sys.argv[3]))
    else:
        with ProcessPoolExecutor(4) as ex:
            for line in ex.map(one_example, sorted(glob.glob(os.path.join(sys.argv[1], "*.mp4")))):
                print(line, flush=True)
        sheet()
