---
name: make-town-video
description: Make a finished vertical "In this town..." Roblox-style story Short from an idea or a script, start to finish (script, characters, staging, voice, checks, render). Use when the user says "make a video", gives an "in this town / in this world" idea, pastes a script, or says "render it". Talks to the user like a beginner and does all the commands for them.
user-invocable: false
---

# Make a town story video

The user talks; you do the work. Keep them posted in short, friendly lines ("Writing the script...", "Now drawing
the video, this part takes a while"). Never show them JSON or code unless they ask.

## STOP: the rules that are never skipped

These come from the user's rejected videos. Breaking ANY of them = the video fails. No exceptions, no shortcuts,
no "close enough". If a rule cannot be met, tell the user before rendering.

1. Before writing plan.json, read the WHOLE of `my-notes/viral/CRAFT_BIBLE.md` (how viral videos are made: pace,
   shot sizes, camera moves, angles, world, light, acting, text, sound) and `bounce/STORY_PIPELINE.md`. Every line
   of the bible is a MUST.
2. Script: 200-230 words for 61-65 s (3.2-3.7 words/s). Never speed the voice up.
3. Lines on screen 1.4-2.6 s; shot median 1.3-1.7 s; never a line under 0.8 s.
4. No slow zoom on every shot: the engine mixes push/still/pull by itself. Strong moves only on shocks.
5. ~50 % close-ups (faces with big emotions, the named object filling the frame), ~30 % medium, ~20 % wide.
   The subject of the line is BIG in frame. Nothing important cut by the frame edge (signs, heads).
6. A town = hundreds of houses, depth (foreground, middle, back), detail and many colours. Warm sunlight unless
   the mood says otherwise.
7. Every outdoor beat has 5-8 extras.
8. `check` must say 0 problems (including PACE) before the preview.
10. **Before planning shots, LOOK at the shot reference boards** `my-notes/viral/refs/*.jpg` (read
   `my-notes/viral/refs/REFS.md` first): real frames from the viral hits, grouped by kind of shot (faces, rule
   signs, inserts, wide world, action, angles, light, graphic extras, first and last frames). Every shot in the
   plan names the board it copies. Also read `my-notes/viral/SHOT_NOTES.md` "TOTALS" (what all 17 hits do).
11. Every rule / number / name / day / time in the script becomes a READABLE picture (sign, counter painted in the
   set, overlay text, label tag, calendar, clock). Every noun the narrator says gets one insert shot. 20-35 % of
   shots are still. Escalate the main gag 3-4 times with wider shots. One anchor shot returns 3+ times.
   Put names, numbers and rule words in `"key_words"` in plan.json so their captions turn yellow.
9. After the preview, measure it (`my-notes/viral/measure.py --one`) and compare with the bible. Every new mistake
   becomes a new rule in the bible / skills / code, and is synced to the Claude skill folder and GitHub (step 8).

## 0. Ready?

If `settings.json` is missing or a command says something isn't installed, use the `setup` skill first.

## 1. The story

- **They pasted a script:** use it word for word. Only change it if they ask. If a line names something the engine
  can't show (see step 3), tell them which line and suggest a small rewording.
- **They gave an idea:** write the script with the `town-story-scripts` skill. Show them the script (just the text,
  plus the title) and ask "Want me to make this, or change anything?" Wait for a yes.
- **They have nothing:** use `town-story-scripts` to pitch 3 ideas and let them pick.
- **Length:** default **61-65 seconds** (user decision 2026-12-05). Other lengths only if the user asks.
- Pick a short folder name: lowercase, underscores (`nose_grows`).

## 2. Start it

```
python make_video.py new <name> --text "<the whole script>"
python make_video.py cast
```

That makes `bounce/clips/<name>/` with `script.txt` and a starter `plan.json` (one beat per sentence).
**Every video gets brand-new main characters** made for that story with the `new-character` skill (hero with one
stand-out outfit, villain with a big scary/strange face, loved one, friend; good = gold/white, evil = red/black).
Never reuse last video's main characters. Do NOT delete the old bundled characters: new ones are built from their
clothes, and they fill the background as extras. Show the user a picture of only this video's new characters
(`python tools/cast_picture.py <name1> <name2> ...`), not the old full cast sheet.

## 3. Stage it: write plan.json

Before the first video in a session, read:
0. `my-notes/viral/CRAFT_BIBLE.md`: the whole file (how the viral videos are shot; every rule is a MUST).
   Then `my-notes/viral/refs/REFS.md` and LOOK at every board image in `my-notes/viral/refs/` (10 pictures).
   Write a shot plan first (one row per line: board, size, angle, what fills the frame, extras/effects), then
   turn it into plan.json.
1. `bounce/STORY_PIPELINE.md` (all rules: hooks, sets, props, verbs, checks): the whole file.
2. The docstring at the top of `bounce/tools/plan_story.py` (the plan.json format and every verb).
3. `examples/demo/plan.json` (a small working example).

Then fill in every beat:
- `"cast"`: role -> character name (`{"leo": "red", "mia": "mia"}`).
- Each beat: `"set"` (the place the line names: school_front, school_hall, cafeteria, bedroom, driveway, park,
  playground, dining_room, doctor_office, north_pole, baseplate, ...), `"place"` (where everyone stands:
  `[x, y, yaw]`, yaw 0 faces the camera), `"do"` (actions on words: `"at": "w3"` = the 4th word of that beat).
- **Beat 1 is the hook:** the rule happening with big motion from the first frame (run, fall, crash, crowd...).
- Every object, place and action a line names must be on screen (props, `hold`, verbs). See STORY_PIPELINE.
- Shots are automatic. Add `"shots"` only to fix a problem or to make a story moment. Sizes are `wide`,
  `medium`, `close`, `xclose`. One shot for a line under 2.5 s, two for a longer line, never more. Don't write
  `"move"` unless the moment needs it (reveal = `pull`, scale = tilt/`orbit`, shock = `punch`); the engine picks
  gentle varied moves itself. Plan the size mix: ~50 % close, ~30 % medium, ~20 % wide/aerial, and vary the angle
  every cut (CRAFT_BIBLE sections 3-5).
- Frame check: a sign's whole text must fit in its shot; the line's subject must be big (at least a third of the
  frame for the hook). If a close shot cuts something, use a wider size.
- **The town must look full of people (user rule 2026-12-05).** A town has lots of people, so every outdoor or
  public beat needs 5-8 extras in the background: `"life": [walkers, groups]`, e.g. `[4, 3]` or `[5, 3]`. Use
  `[0, 0]` (nobody) only for a scene that really is alone (inside a small room, a lonely climb, a close-up where
  the line says alone). Group scenes (crowd, digging, panic) also put 2-4 extra named people in `place` doing the
  action. A set without `lanes` gets NO walkers by default, so always write `life` yourself there.
  When `check` says CLIP (extras walking through each other), fix it with fewer walkers + more groups (groups
  stand still, so they don't collide), e.g. `[2, 4]`, or by moving the named people; NOT by dropping to 0-1 people.
- **The town must look as BIG as the script says (user rule 2026-12-06).** A town has hundreds of houses, not 9.
  Whatever the town sits on (a giant animal, a cloud, a turtle...), build it huge and cover it with hundreds of
  houses (rows, streets, rooftops to the horizon), so every wide shot reads as a real town, never a small village.
  When you build a new set, count the houses before rendering: under ~100 visible in the wide shot = not done.
- If no set fits a place in the script, you can build one (STORY_PIPELINE "Making and keeping new sets"), or pick
  the closest set. Tell the user which.

## 4. Voice

```
python make_video.py voice <name> --target <seconds>
```

Uses the voice in settings.json (free Microsoft voice by default; falls back to free Kokoro if that fails).
**Only these built-in voices (user rule 2026-12-07).** Never use an online demo voice site (e.g. Chatterbox on
HuggingFace): it is slow, times out, and joining its pieces made glitches and a slow voice (2.85 words/s).
Make the whole narration in one go, never in joined pieces.
`--target` is the length they wanted. If the user recorded their own voice, put it at
`bounce/clips/<name>/audio/vo_raw.mp3` first; it always wins. `--redo` makes a fresh voice after a script change.

**Pace rules (user rule 2026-12-06, our rejected 2026-12-06 video was "too fast, nobody can follow"):**
- The voice is never sped up (speed 1.0, vo_prep no longer squeezes it). If it prints "WARNING: voice is ...
  Cut about N words", cut those words from script.txt and remake the voice with `--redo`.
- `check` prints the voice pace: it must be 3.0-3.9 words/s (viral median 3.5).
- Don't "fix" pace by going to the other extreme: shots still change every 1.3-1.7 s like the viral videos, the
  camera still moves on most shots, just gently. Copy the viral numbers in CRAFT_BIBLE.md, not the opposite.

## 5. Check and fix (repeat until 0 problems)

```
python make_video.py check <name>
```

Fix **every** problem it lists in plan.json, then run it again. What the tags mean and how to fix each is in
STORY_PIPELINE section 5 (PICTURE, BACK, BLOCK, INSIDE, EDGE, TINY, CLIP, HOOK). Typical fixes: turn people to face
the camera, move them apart, give a shot a different `az` or size. Never fix CLIP by emptying the town: keep 5-8 extras (see section 3).

## 6. Preview = the finished video (ONE preview only)

**Fixed method (user decisions 2026-12-05 and 2026-12-07):** the preview (540x960) IS the video to post. Make it
**exactly once**. Never run `preview` a second time unless the user asks for it in words.
- **540x960 only. 1080x1920 / 720x1280 / upscaling are removed: never render or upscale to them.** (`final` now
  just does the same 540x960 render.)
- **Only ONE Blender at a time** (`--jobs 1`, `render_jobs: 1`). Never 2, 3 or 4 in parallel: on a laptop with
  built-in graphics (e.g. Intel HD 620) parallel renders crash Blender.
- Colour grading also runs one at a time (`--jobs 1`); if it still fails, finish with `--grade none` and say so.
- On a normal laptop one 1 minute video takes about 2.5 hours.

So get everything right BEFORE the one preview: fix every `check` problem, and think through each shot (place,
faces toward the camera, nobody tiny, the camera not inside a wall or a thick object like a pillar or stream).

Tell the user: "Making the video now. This is the slow part (about 2-3 hours for a 1 minute video)."
Don't tell the user when to render (night etc.): that's their choice.

```
python make_video.py preview <name>
```

Run it in the background, and in a way that keeps running if the chat or tool times out (it is long). If it stops
halfway, run the same command again: it continues. Before joining, make sure every segment has all its frames
(no segment folder half empty); re-render only the missing segments, never the whole video.

Then **look at the contact sheets yourself**: `bounce/clips/<name>/sheet_01.jpg`, `sheet_02.jpg`, ... (one row = a
few seconds). If you see a bad shot, tell the user what and where (the time), and ASK before rendering again.
You may fix plan.json and run `check` (fast) without asking. Never start a re-render on your own.

Then **measure it against the viral videos** (a few minutes, no re-render):

```
python my-notes/viral/measure.py --one bounce/clips/<name>/out.mp4 <scratch folder>
```

Compare its shot lengths, camera moves, warm/cool, saturation and brightness with CRAFT_BIBLE sections 2-7, and look
at its `shots_01.jpg` next to a viral one (e.g. `my-notes/viral/ZN89p9YWB/shots_01.jpg`). Every difference you
find: write it as a rule in CRAFT_BIBLE.md (and fix the code if the code caused it), so the next video doesn't
repeat it. Tell the user in one line what you found.

## 7. No final step

There is no separate final or 1080 version any more (user decision 2026-12-07). The one 540x960 render is it.

## 8. Done!

- Tell them the file: `bounce/clips/<name>/out.mp4` (540x960 preview, ready to post on YouTube Shorts / TikTok). Open the
  folder for them if you can.
- Say what you checked (the pictures) and what you could not (you can't hear it): ask them to listen to the voice.
- **Music (optional):** without a music file, a soft background bed is made automatically. For real music: free
  instrumental tracks from the YouTube Audio Library (studio.youtube.com -> Audio library) or pixabay.com/music.
  Save it as `bounce/clips/<name>/audio/music.mp3` (no singing!), then run `python make_video.py post <name>` (a
  few seconds; it only redoes the sound and captions).
- Want changes? Small sound/caption changes: `post`. Picture changes: edit plan.json, `check`, then ask before running `preview` again (2-3 hours).

## 9. Every mistake becomes a rule (user rule 2026-12-06)

The point of every video is to make the skill better until videos come out viral-level by themselves (also for
people who use this skill from GitHub, and for other AI tools). So whenever the user, `check`, `measure.py` or your
own look at the sheets finds a mistake:
1. Fix the cause: the code (bounce/...), the bible (`my-notes/viral/CRAFT_BIBLE.md`), or the skill text.
   Fix the whole craft area, not just the one thing named (the user doesn't know film words: if they say "too
   fast", also check voice speed, line length, cut length and camera moves).
2. Don't overcorrect: copy the viral numbers, never the opposite extreme.
3. Copy the changed skill files to the user's Claude skill folder if they live there, and push skills + tools +
   notes to the GitHub repo (never this user's own stories, scripts, plans or story-only sets).
