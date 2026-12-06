---
name: roblox-video
description: The one shortcut for everything in this folder. Makes a finished vertical "In this town / In this world / In my world..." Roblox-style story Short from an idea, a script or nothing at all, and also handles setup, video ideas, scripts, titles and new characters. Use when the user types /roblox-video, says make a video, gives an idea or script, wants ideas or a title, wants a new character, or something needs installing.
---

# /roblox-video: the one shortcut

Everything goes through this one shortcut. Read `CLAUDE.md` first, then pick the guide below for what the user
wants, read that guide's SKILL.md and follow it exactly. Run every command from this project folder.

| the user wants... | read and follow |
|---|---|
| a video (idea, script, or "make a video") | `.claude/skills/make-town-video/SKILL.md` |
| ideas, a script, a hook or a title | `.claude/skills/town-story-scripts/SKILL.md` |
| a new character or different clothes | `.claude/skills/new-character/SKILL.md` |
| setup, or something is not installed / `settings.json` is missing | `.claude/skills/setup/SKILL.md` |

**Nothing in these guides is optional.** Read each guide and the notes it names (`my-notes/viral/VIRAL_BANK.md`
for the story, `my-notes/viral/CRAFT_BIBLE.md` for how it is shot) in full before acting, and follow every rule
exactly. Never skip one to save time or tokens; if a rule cannot be met, say so to the user before rendering.
Every mistake found later becomes a new rule (make-town-video step 9).

With no words after `/roblox-video`, start a new video: pitch 3 ideas (town-story-scripts) and let them pick.

A video always uses the others along the way: the script from `town-story-scripts`, brand-new main characters
from `new-character`, and `setup` if anything is missing. Those guides are hidden from the / menu on purpose, so
`/roblox-video` is the only shortcut people see.

**Default voiceover & music:** Use `chatterbox` (`assets/voice/ref_neyro_studio.wav`, `seed=42`, `exaggeration=0.68`, `temperature=0.70`, `atempo=1.14`) via `audio_tools/make_voice.py` and `assets/voice/bgm_neyro.wav` via `audio_tools/mix.py`.
