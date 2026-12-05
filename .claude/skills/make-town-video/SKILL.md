---
name: make-town-video
description: Make a finished vertical "In this town..." Roblox-style story Short from an idea or a script, start to finish (script, characters, staging, voice, checks, render). Use when the user says "make a video", gives an "in this town / in this world" idea, pastes a script, or says "render it". Talks to the user like a beginner and does all the commands for them.
user-invocable: false
---

# Make a town story video

The user talks; you do the work. Keep them posted in short, friendly lines ("Writing the script...", "Now drawing
the video, this part takes a while"). Never show them JSON or code unless they ask.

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
- Shots are automatic. Add `"shots"` only to fix a problem. Sizes are `wide`, `medium`, `close`, `xclose`.
- **The town must look full of people (user rule 2026-12-05).** A town has lots of people, so every outdoor or
  public beat needs 5-8 extras in the background: `"life": [walkers, groups]`, e.g. `[4, 3]` or `[5, 3]`. Use
  `[0, 0]` (nobody) only for a scene that really is alone (inside a small room, a lonely climb, a close-up where
  the line says alone). Group scenes (crowd, digging, panic) also put 2-4 extra named people in `place` doing the
  action. A set without `lanes` gets NO walkers by default, so always write `life` yourself there.
  When `check` says CLIP (extras walking through each other), fix it with fewer walkers + more groups (groups
  stand still, so they don't collide), e.g. `[2, 4]`, or by moving the named people; NOT by dropping to 0-1 people.
- If no set fits a place in the script, you can build one (STORY_PIPELINE "Making and keeping new sets"), or pick
  the closest set. Tell the user which.

## 4. Voice

```
python make_video.py voice <name> --target <seconds>
```

Uses the voice in settings.json (free Microsoft voice by default; falls back to free Kokoro if that fails).
`--target` is the length they wanted. If the user recorded their own voice, put it at
`bounce/clips/<name>/audio/vo_raw.mp3` first; it always wins. `--redo` makes a fresh voice after a script change.

## 5. Check and fix (repeat until 0 problems)

```
python make_video.py check <name>
```

Fix **every** problem it lists in plan.json, then run it again. What the tags mean and how to fix each is in
STORY_PIPELINE section 5 (PICTURE, BACK, BLOCK, INSIDE, EDGE, TINY, CLIP, HOOK). Typical fixes: turn people to face
the camera, move them apart, give a shot a different `az` or size. Never fix CLIP by emptying the town: keep 5-8 extras (see section 3).

## 6. Preview = the finished video (ONE preview only)

**Fixed method (user decision 2026-12-05):** the preview (540x960) IS the video to post. Make it **exactly once**.
Never run `preview` a second time, and never run `final`, unless the user asks for it in words.
On a normal laptop one preview of a 1 minute video takes about 2.5 hours, and a final about 4-5 hours more.

So get everything right BEFORE the one preview: fix every `check` problem, and think through each shot (place,
faces toward the camera, nobody tiny, the camera not inside a wall or a thick object like a pillar or stream).

Tell the user: "Making the video now. This is the slow part (about 2-3 hours for a 1 minute video)."
Don't tell the user when to render (night etc.): that's their choice.

```
python make_video.py preview <name>
```

Run it in the background if you can. If the computer struggles, set `"render_jobs": 1` in settings.json.

Then **look at the contact sheets yourself**: `bounce/clips/<name>/sheet_01.jpg`, `sheet_02.jpg`, ... (one row = a
few seconds). If you see a bad shot, tell the user what and where (the time), and ASK before rendering again.
You may fix plan.json and run `check` (fast) without asking. Never start a re-render on your own.

## 7. Final (only if the user asks)

`final` redraws the whole video in 1080x1920 (sharper, same story/shots/sound), about 4-5 more hours. Only run it
when the user asks for higher quality. `--hq` = even higher quality, about 2x slower again.

```
python make_video.py final <name>
```

## 8. Done!

- Tell them the file: `bounce/clips/<name>/out.mp4` (540x960 preview, ready to post on YouTube Shorts / TikTok). Open the
  folder for them if you can.
- Say what you checked (the pictures) and what you could not (you can't hear it): ask them to listen to the voice.
- **Music (optional):** without a music file, a soft background bed is made automatically. For real music: free
  instrumental tracks from the YouTube Audio Library (studio.youtube.com -> Audio library) or pixabay.com/music.
  Save it as `bounce/clips/<name>/audio/music.mp3` (no singing!), then run `python make_video.py post <name>` (a
  few seconds; it only redoes the sound and captions).
- Want changes? Small sound/caption changes: `post`. Picture changes: edit plan.json, `check`, then ask before running `preview` again (2-3 hours).
