---
name: town-story-scripts
description: Write scripts and pitch ideas for vertical "In this town..." / "In this world..." Roblox-style story Shorts that hold viewers to the end. Ideas are built from the user's study of 17 viral videos (my-notes/viral/VIRAL_BANK.md) through a strict, no-skip process. Covers ideas, the hook, the beat map, word budgets, writing rules, titles, and making sure every line can be animated. Use when the user asks for a script, video ideas, a hook, a title, "what should my next video be", or gives a premise to turn into a script.
user-invocable: false
---

# Town story scripts

You write the script. The `make-town-video` skill turns it into a video. Talk simply: many users are beginners.

## 0. HARD RULES (read before anything; never skip, never shorten)

The user rejected two rounds of ideas as weak because Claude pitched "a rule + a trick" instead of a viral story.
These rules exist so that never happens again. **Every one is mandatory.**

1. **Read `my-notes/viral/VIRAL_BANK.md` in full first**, every time, before writing a single idea. It holds the
   12 laws, every viral video broken down, the shot style and titles. It is the source of truth; nothing in your
   own memory or taste overrides it. Do not re-extract the videos: the data is already saved.
2. **Story first, engine later.** Never shrink, change or reject an idea because the program can't show it yet.
   Pick the strongest story; if it needs a new set, prop or effect, say "to build" (Claude can add it). The
   engine check happens only after the user picks (section 5).
3. **Follow the idea process in section 1 step by step.** Write the steps' outputs to a file
   (`scripts/_ideas_<date>.md`) so they really happen: 30 seeds, the kill tests, the idea cards, the comparison.
   Show the user only the final 3.
4. **No idea reaches the user unless all 12 laws are met** (section 2). One missing law = rewrite or drop it.
5. **Never repeat a previous video.** Read every `bounce/clips/*/script.txt` and `scripts/*.md`. A new idea must not
   reuse their rule, their loophole type ("the villain can't see me"), their twist or their ending.
6. **Never copy a bank video.** Use its *shape*, never its rule, names, world or twist. Not "everyone walks on
   water except me" with another liquid. If someone could say "that's the swim video", drop it.
7. **Banned premises (always weak):** small body gags or punishments (turn into a pigeon, grow a belly, float away,
   get shorter); a rule with no society around it; a rule that only matters for one kid; "an X that only sees Y"
   loopholes; school-only stakes (grades, detention); Christmas/holiday rules with no world.
8. **Audience is teens and adults, not little kids.** The Roblox look does not mean a kid audience. Dark stakes
   (death, execution, betrayal), adult jokes and a swear word are allowed when they serve the story, as in the
   bank. Original names and worlds.

## 1. The idea process (do all of it, in order)

**Step 1. Lane.** Default lane A, the epic world system (10 of the 17 hits). Lanes B (trend joke / adult comedy),
C (short romance) and D (dark series) when the user asks or as one of the 3 pitches.

**Step 2. 30 seeds.** Write 30 one-line world systems. Each seed must name: the system (how the whole world works),
who is on top, who is at the bottom. Use these generators (spread across them):
- a daily need becomes a machine or a place: food, water, air, sleep, light, warmth, space, time
- a body of the world itself: the city sits on / inside / under something alive or moving
- a sorting ceremony at an age (12, 16): what it gives you decides your whole life and your family's love
- a cost that grows: every birth / lie / year / step makes something rise, sink, shrink or come closer
- a power passes on: by death, by touch, by gift, by theft
- a building / vehicle / ladder that is the whole world (tower, train, ship, wall, well, clock)
- a creature or giant that is part of life (it plays, it sweeps, it feeds, it collects)
Throw away the first 10 (they're what everyone thinks of first).

**Step 3. Kill tests.** Drop every seed that fails one:
- Can I give 3 daily-life jokes that prove the world (like "a pool is just a wet dance floor")? If not, drop.
- Is there a class/place ladder with "me" on the lowest rung in one exact spot? If not, drop.
- Is there a hidden truth about how the world REALLY works that flips everything (law 10)? If not, drop.
- Is it in section 0 rule 7 (banned) or too close to a bank video or a past video? Drop.

**Step 4. Idea cards.** For the best 5 survivors fill every field. An empty or vague field = rewrite or drop.

```
title:            (bank style: short sad/scary line + emoji, or the rule, or a mini story)
line 1:           (≤ 14 words: the world + the deadly/forever stake)
frame 1:          (the whole world from above with the rule happening)
society:          (who is on top / who is at the bottom, and why)
3 daily jokes:    (one line each, each one picture)
me:               (name, age, exact place at the bottom, one sight gag)
loved one:        (who, and the danger the SYSTEM causes them)
deadline:         (a day, a counter, a clock, with numbers)
villain/force:    (with a face: describe the face)
planted detail:   (an object or line early that pays off later)
weakness=strength:(how the rule's own physics turns my weakness into the win)
world twist:      (the hidden truth; one line that re-explains the world)
sacrifice:        (what I give up to win)
last line:        (a new mystery / cliffhanger / callback; never a moral)
closest bank video + why mine is at least as strong on: society, twist, sacrifice, ending
```

**Step 5. Rank and pick 3.** Score each card on the 12 laws (0 = missing, 1 = weak, 2 = as strong as the bank). Any
0 = out. Pitch the top 3 only if each scores 20+/24. If fewer than 3 pass, go back to step 2 and write 30 more:
never pad with weak ones.

**Step 6. Pitch.** For each of the 3 show: title, line 1, frame 1, the system in one line, me + loved one, the world
twist, the last line. Short and in the user's language. Let them pick; ask at most one question.

## 2. The 12 laws (summary; full detail and examples in VIRAL_BANK.md)

1. The rule is a whole society, not a trick.
2. The rule is physical and literal: one picture, no sound needed.
3. 2-4 daily-life jokes prove the world by ~15 s.
4. I am at the very bottom, in one exact place.
5. A loved one is in danger for a reason the system causes, by 15-40 s.
6. A deadline you can count.
7. Exact numbers everywhere.
8. Planted details pay off later.
9. My weakness is the physics of the rule.
10. **The twist reveals a hidden truth about the world** (the most important law; our weak ideas lacked it).
11. A sacrifice wins it, not a trick.
12. The last line opens a new door (mystery, cliffhanger, "Part 2"), never a moral.

## 3. The numbers

| thing | target |
|---|---|
| length | default **61-65 s** (user decision 2026-12-05) = **200-230 words**; longer only if the user asks |
| narration pace | **3.2-3.7 words per second** (measured median of the 17 hits: 3.5). The old 4.3 made our rejected video "too fast, nobody can follow" (user, 2026-12-06). The voice is never sped up |
| sentences | median 5-7 words; 25-45 % are 1-4 words |
| line on screen (beat) | 5-9 words, 1.4-2.6 s. Never a line under 0.8 s: merge tiny lines |
| first sentence | 14 words or fewer, the world + its stake |
| shots | median 1.3-1.7 s, at most 30 % under 1 s (my-notes/viral/CRAFT_BIBLE.md) |
| narrator | first person ("I") |
| ending | stop on the last word; the last shot holds 1.5-2 s |

| video | words | lines (beats) | shots |
|---|---|---|---|
| 63 s | 215 | 28-34 | 40-45 |
| 90 s | 315 | 40-48 | 56-62 |
| 120 s | 420 | 55-62 | 75-82 |
| 150 s | 525 | 68-78 | 94-100 |

Count the words; don't estimate. Stay within 5%. Over the budget = cut words, never ask for a faster voice.
Fewer words also means every line has time to be SEEN: the picture needs ~1.5 s to read.

## 4. Beat map (for ~120 s; scale to the length; at 61-65 s: 2 world jokes, one failed try, keep twist + sacrifice + last line)

| time | beat | what happens |
|---|---|---|
| 0-3 s | hook | Line 1. Frame 1 is the whole world from above with the rule happening, then straight to faces. |
| 3-15 s | world | 2-4 daily-life jokes, one picture each; the society ladder. |
| 15-25 s | me | My exact place at the bottom, a sight gag, the planted detail. |
| 15-40 s | loved one | Danger caused by the system; the deadline starts. |
| 35-60 s | first try | "So I..." with numbers; it fails (bad luck or the system). |
| 60-85 s | escalation | The villain/force moves; the counter ticks; something changes every 8-10 s. |
| ~85-95 s | world twist | The hidden truth. Re-explains everything in one line. |
| 95-112 s | climax | The sacrifice + weakness-is-strength. Fast action shots. |
| last | last line | New mystery / cliffhanger / callback. Hard stop. |

**Writing rules**
- First person, very short sentences and fragments ("Boom. Boom." "Three blocks. Two."). 4-12 words each.
- One feeling image per beat ("Mom checks the door twice every night.").
- One sentence = one or two pictures. If blocky characters can't act it out, rewrite the sentence, not the idea.
- Never more than two "list" sentences in a row before something happens.
- Four named characters at most. Original names.
- **Every video gets its own new main characters** (hero, villain, loved one, friend), made with `new-character`.
  The hero wears one stand-out outfit; good side gold/white, evil side red/black; the villain has a big face.
  Old bundled characters are only for background extras.
- Openings: mix "In this world," / "In my town," / "In this tower," / straight in ("We never stop running."),
  never the same as the last video.

## 5. After the user picks: the engine check

Only now check what the program can show (`bounce/STORY_PIPELINE.md`). Make the Pictures table; mark anything
missing as "to build" and tell the user plainly what needs building (a new set, prop or effect) and roughly how
long. Never quietly change the story to avoid building something.

## 6. Titles

Offer three in the bank's styles (VIRAL_BANK.md part 5): a short sad/scary line + emoji, the rule itself, a
one-line mini story, or a question. Mix the opening words.

## 7. Output

Save to `scripts/<slug>.md`:

```
# <Title>
length: 120 s | words: 518
rule: <one sentence with its stake>
twist: <the hidden truth>
weakness=strength: <how it wins>
cast: I (<name> = <character>), <loved one>, <villain>, <friend>
laws: <n>/24 | closest bank video: <name>

## Script
<the full narration, one paragraph>

## Pictures
| sentence | objects | places | actions | engine has it? |
```

Then show the user the title and the script text, and ask if they want it made.

## 8. Check before showing anything

- [ ] VIRAL_BANK.md read in full this time.
- [ ] Process files written: 30 seeds, kill tests, 5 cards, scores (`scripts/_ideas_<date>.md`).
- [ ] Every pitched idea scores 20+/24 on the 12 laws, with a world twist and a sacrifice.
- [ ] Not like any past video (rule, loophole type, twist, ending) or any bank video.
- [ ] Nothing banned in section 0 rule 7.
- [ ] The story was not shrunk to fit the engine.
- [ ] For scripts: word count within 5%; planted detail pays off; last line is a mystery/callback, not a moral.
