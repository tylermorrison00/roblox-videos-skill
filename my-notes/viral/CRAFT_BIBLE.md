# Craft bible: how the viral videos are MADE (every part, with numbers)

Measured 2026-12-06 on the user's 17 viral example videos with `my-notes/viral/measure.py`
(numbers per video: `my-notes/viral/MEASURE_SUMMARY.json`; one picture per shot: `my-notes/viral/<id>/shots_NN.jpg`),
and compared with our own 2026-12-06 video, which the user rejected ("too fast, slow zoom on every shot, voice
rushed, cut-off pictures, a town of 9 houses"). VIRAL_BANK.md covers the STORY (12 laws). This file covers
everything else. **Every rule here is a MUST. Read the whole file before staging any video. Do not skip a line.**

Only the story, world and concept are ours. Everything else (pace, voice, shots, camera, light, world detail,
captions, sound, title) copies the viral videos.

---

## 1. Length and word budget

| what | viral | rule |
|---|---|---|
| video length | 26-442 s; Roblox stories 93-174 s; ours fixed at 61-65 s | 61-65 s |
| narrator speed | 2.7-4.8 words/s, median **3.5** | **3.2-3.7 words/s**. A 63 s video = **200-230 words**, never 277 |
| voice speed-up | none (natural read) | voice speed 1.0, never atempo above 1.0. Too long = cut words |
| words per sentence | median 5-7 | median 5-7; 25-45 % of sentences are 1-4 words ("Boom.", "Three days.") |
| words per beat (line on screen) | | **5-9 words, 1.4-2.6 s** on screen. Never under 0.8 s (check: PACE) |

## 2. Shots and cutting

| what | viral (Roblox stories) | rule |
|---|---|---|
| shot length median | 1.3-1.7 s | 1.3-1.7 s |
| shots under 1 s | 17-34 % | at most 30 % |
| shots over 3 s | 0-13 % (except flying/running camera videos) | max 3 s unless a long flying reveal |
| shots per line | | 1 shot for a line under 2.5 s, 2 for longer. Never 3 shots in 2 s |
| cut type | 85-95 % hard cut, 5-15 % crossfade, rare white flash (magic), black (death / time jump) | same |

Our rejected video for comparison: median 0.88 s, 61 % under 1 s, 75 shots in 63 s. That is why "nobody can follow".

## 3. Shot sizes (what fills the frame)

From the shot sheets (Last Guardian, Swim, Lily pad):
- **~50 % close-ups**: a face (with a BIG emotion) or the object the line names fills the frame (face top at
  10-20 % from the top, chest at the bottom). One close-up per noun the narrator says.
- **~30 % medium**: 1-3 people, knees/waist up, doing the action.
- **~20 % wide / aerial**: the whole town or crowd, top-down or high angle. Used for places, scale, reveals.
- The thing the line is about is BIG in the frame. Never a tiny subject in a big empty sea/sky (our rejected
  hook: the giant animal was a speck = viewer sees nothing).
- **Nothing important is cut by the frame edge**: whole sign text, whole head, whole prop. If something is cut,
  pull the camera back or turn it. Do not zoom in on a sign that does not fit ("YEARS AG" = wrong).
- Leave the caption band (55-70 % from the top) free of faces' eyes and sign text.

## 4. Camera moves inside a shot

| move | viral share | how much |
|---|---|---|
| gentle push in | ~60 % | 6-12 % over the whole shot (not 25 %+, not on every shot) |
| still / handheld float | ~20 % | none |
| pull out | ~15 % | 5-10 %; for reveals of size, loneliness, "everyone else" |
| pan / orbit / tilt | as needed | follow a walker, reveal a tall thing (tilt up a giant), circle a crowd |
| crash zoom / shake / punch | only on shocks | the hook, a scream, an impact, a twist line. Max 1 per ~8 s |

The engine now cycles these automatically (`CAM_MIX` in bounce/tools/plan_story.py). Only set `"move"` in a
shot to make a story moment (reveal = pull, shock = punch/crash, scale = tilt).

## 5. Camera angles

- Eye level for feelings and talking.
- **Top-down / high** on towns, crowds, circles, squares, maps of the world (frame 1 is usually this).
- **Low angle** looking up at villains, giants, the mayor, anything powerful or huge.
- Over-the-shoulder when one person faces another or faces the danger.
- Looking straight down shafts / up from underwater at shadows for depth and fear.
- Vary angle every cut: never two cuts in a row from the same angle and size.

## 6. The world (sets)

- **A town looks like a real town: hundreds of houses** (lily pad: rows and rings of houses to the horizon).
  Count before rendering: under ~100 houses visible in the wide shot = not done.
- Whatever it sits on (a giant animal, cloud, lily pad) is HUGE compared with the houses.
- **Depth in every shot**: something in the foreground (plants, a fence, a market stall), the action in the
  middle, the town or landmark behind. Never a flat empty floor with one prop.
- **Detail**: trees, flowers, lamps, market stalls, laundry, boats, bridges, signs, paths. Every place has its own
  props that prove the rule (boots by the bed on the wet edge, stilts, a height marker).
- **Many colours**: houses in many colours, green plants, warm wood. One-colour sets (all blue sea + blue animal +
  grey shacks) read as empty.
- Crowds in public places (squares, piers, stands). Every outdoor beat 5-8 extras; group scenes more.

## 7. Light and colour

| what | viral | ours (wrong) | rule |
|---|---|---|---|
| warm / cool | +0.03 to +0.13 (warm sunlight) | -0.13 (cold blue) | warm sun by default; cold only for night/fear/sea depth beats |
| saturation | 0.3-0.65, median ~0.47 | 0.54 | rich but not neon |
| contrast | 0.18-0.29 | 0.20 | strong shadows, bright highlights |
| brightness | 0.35-0.6 | 0.50 | darker for dark stories (Last Guardian 0.41, healer 0.28) |

- Colour tells the story: gold/white = good, rich, heaven; red/black = evil, danger; blue = calm/sad/water.
- Light changes with the story: day for normal life, golden sunset for hope/goodbye, red for danger, night/storm
  for the dark turn. A mood change in the story = a light change.
- Hero has one stand-out outfit colour nobody else wears; villain has his own colour.

## 8. Characters and acting

- Big cartoon emotions on close-ups: shock, cry, terror, evil grin. The face IS the shot.
- Bodies act: hold things, point, swim, run, fall, hug, carry. Not just standing facing the camera.
- Every named person has a look you can recognise in 0.5 s (hair, outfit colour).
- Villain/hero names and important words on screen in red or yellow capitals.

## 9. Text on screen

- Captions: one word at a time (1-2 words), bold white, black outline, middle-low (~60 % from top),
  key words (numbers, names, the rule) in red or yellow, a little bigger.
- Big full-screen signs for rules and counters ("TOWN RULE #1", "100 YEARS", "DAY 3", "1 MINUTE").
  The whole sign must fit in frame.

## 10. Sound

- Voice clear on top, loudness about -14 LUFS for the whole video (viral -10 to -19, most -14 to -15).
- Music bed under the voice the whole time, changing with the mood (calm -> tense -> sad -> hopeful).
- A sound effect on every impact, splash, sign pop and reveal. Silence for 0.3-0.5 s before a twist line.

## 11. Hook and ending

- Frame 1: the rule happening, big, readable without sound (the subject fills at least a third of the frame).
  Something moves hard in the first second.
- First word at 0.0 s (every viral video starts talking immediately).
- Ending: the last line opens a new door (mystery), the last shot holds 1.5-2 s so it can be read. No moral.

## 12. Story, script, title

See VIRAL_BANK.md (12 laws, writing voice, titles) and the town-story-scripts skill. Those are MUST too.

---

## How to keep this right (the loop)

1. `python make_video.py check <name>` now also checks PACE (words/s, shot lengths, too-short lines).
2. After the ONE preview: `python my-notes/viral/measure.py --one bounce/clips/<name>/out.mp4 <scratch dir>` and
   compare its numbers with section 1-7. Look at its `shots_01.jpg` next to a viral `shots_01.jpg`. Write every
   difference you find here as a new rule (and in the code if the code caused it), so it never happens again.
3. New example videos from the user: run `extract.py` then `measure.py` on them, update the tables here.
