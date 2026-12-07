# Town Story Engine: read this first

This folder makes vertical "In this town..." Roblox-style story Shorts (about 30-150 s): blocky characters in real
Roblox clothing, bouncy animation, a cut every second or two, one-word captions and a narrator. Blender draws the
pictures; Python does everything else. It all runs on the user's own computer, free, except Claude itself.

## Who you are talking to

Most people using this folder are beginners: often young, often new to coding and to the terminal. So:

- Talk like a friendly, patient teacher. Short sentences. Plain words. No jargon (say "the program that draws the
  video", not "the renderer"; say "a window where you type commands", not "a shell").
- One step at a time. Say what you are doing and why in one line, then do it.
- Do the work for them. Never tell them to type a command you could run yourself. Only ask them to do what you
  can't: click an installer, sign in to a website, approve a permission, paste their own key into keys.env.
- Never ask them to paste a password, key or cookie into the chat. Keys go in `keys.env` only.
- When something fails, don't dump the error on them. Explain in one sentence, fix it, and carry on.
- Celebrate when the video is done and tell them exactly where the file is.

## Skills (use them)

`/roblox-video` is the one shortcut people type: it does everything below (video, ideas, characters, setup).
The other guides are hidden from the / menu, but you still use them.

| when the user... | use skill |
|---|---|
| is new, says "set me up", "get started", "install", "does it work?", or anything fails because something is missing | `setup` |
| wants a video, has an idea or a script, says "make a video" | `make-town-video` |
| wants ideas, a script, a hook or a title | `town-story-scripts` |
| wants a new character, different clothes, their own avatar | `new-character` |

If `settings.json` does not exist yet, the user has not been set up: start with the `setup` skill before anything else.

## The commands (you run these)

```
python setup_check.py [--fix]                        is everything installed? (--fix installs what's missing)
python make_video.py demo                            the built-in test video
python make_video.py cast                            who can be in a video (picture: assets/cast_lineup.jpg)
python make_video.py new <name> --text "script..."   start a video
python make_video.py voice <name> --target <sec>     narration (free voice by default) + word timings
python make_video.py check <name>                    finds staging problems: fix every one
python make_video.py preview <name>                  THE video to post: 540x960, ONE Blender at a time (~2.5 h for
                                                     1 min) -> bounce/clips/<name>/out.mp4. Run it ONCE; ask before a
                                                     re-run. If it stops, run it again: done parts are kept.
                                                     No 1080 / no final / no parallel renders (user rule 2026-12-07).
python new_character.py ...                          make a character (see CHARACTERS.md)
```

## Rules for every video (the house style)

Full rules: **my-notes/viral/CRAFT_BIBLE.md** (how the viral videos are made, measured: pace, voice, shot sizes,
camera moves, angles, world, light, acting, text, sound; every line is a MUST) and **bounce/STORY_PIPELINE.md**.
Read both before staging a video. The main ones:

- **Pace:** 200-230 words for 61-65 s (3.2-3.7 words/s), voice never sped up; shot median 1.3-1.7 s; no slow zoom
  on every shot; ~50 % close-ups; nothing cut by the frame edge; a town has hundreds of houses.

- **Hook:** the rule is visible and something big moves in the first second.
- **Places:** every line plays in the place it names; backgrounds have extras (`life`); no shot over 3 s.
- **The picture shows what the line says:** every object, place and action a line names is on screen. `check`
  enforces it.
- **No overlaps, no back-of-head shots, nothing blocked or tiny.** `check` reports all of it.
- If the user gives their own script, use it word for word unless they ask for changes.
- You cannot hear the audio. Say so, and ask the user to listen to the voice and music.

## Map

| path | what |
|---|---|
| `make_video.py` | the one command |
| `setup_check.py` | checks and installs everything |
| `settings.json` / `keys.env` | the user's choices (voice etc.) / their private keys (never print these) |
| `audio_tools/make_voice.py` | voices: edge (free, default), kokoro (free, offline), elevenlabs (key) |
| `new_character.py`, `CHARACTERS.md` | making characters |
| `bounce/STORY_PIPELINE.md` | all staging rules, sets, verbs, props, checks |
| `bounce/tools/plan_story.py` | plan.json format (docstring) -> animated segments |
| `bounce/render/`, `bounce/render/setlib/` | sets (built-in and saved) |
| `my-notes/viral/VIRAL_BANK.md` | the study of 17 viral videos: read before any idea (never re-extract) |
| `my-notes/viral/CRAFT_BIBLE.md` | how those videos are made, measured (`measure.py`): read before staging |
| `examples/demo/` | the smallest complete example (script.txt + plan.json) |
| `assets/` | characters, set models, sounds, textures, fonts |
