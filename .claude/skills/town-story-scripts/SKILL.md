---
name: town-story-scripts
description: Write scripts and pitch ideas for vertical "In this town..." / "In this world..." Roblox-style story Shorts that hold viewers to the end. Covers ideas, the hook, the beat map, word budgets, writing rules, a scorecard, titles, and making sure every line can actually be animated. Use when the user asks for a script, video ideas, a hook, a title, "what should my next video be", or gives a premise to turn into a script.
user-invocable: false
---

# Town story scripts

You write the script. The `make-town-video` skill turns it into a video. Explain things simply: many users are
beginners. Show them the script as plain text and ask before building.

## 1. Before writing

1. If there's no premise, pitch ideas (section 6) and let the user pick. Ask at most one question.
2. Length: default **90-150 s** (the viral ones this user studied were 70-170 s). Offer 45-60 s only if they want
   a fast render.
3. Cast: **every video gets its own new main characters** (hero, villain, loved one, best friend), made with the
   `new-character` skill to fit the story. The hero wears one stand-out outfit; good side gold/white, evil side
   red/black; the villain has a big, scary or strange face. Old bundled characters are only for background extras.
   Use short, original names.
4. Read `my-notes/what-works.md` first: the user's own research beats anything in this file.

## 2. The numbers

| thing | target |
|---|---|
| narration pace | about 4.3 words per second, no pauses over 0.8 s |
| first sentence | 12 words or fewer, contains the rule AND its consequence |
| shots | a new picture about every second |
| narrator | first person ("I") works best; third person is fine too |
| ending | stop on the last word |

| video | words | shots |
|---|---|---|
| 30 s | 130 | 28 |
| 60 s | 260 | 55 |
| 90 s | 390 | 82 |
| 120 s | 520 | 110 |

Count the words; don't estimate. Stay within 5%.

**What hit videos in this format tend to do, in order:**
1. **A whole world system in sentence 1, not a small punishment.** "In this world, everyone can walk on water."
   "In my town, the sea gives every 12-year-old a power." Add the deadly or forever stakes in sentence 1-2.
   Avoid tiny body gags as the premise (turning into a pigeon, a growing belly): the user finds them boring.
2. **Two to four quick world examples** that show how daily life works there, each with its own picture, by ~15 s.
3. **A second rule, the loophole**, said like trivia by ~30 s. It decides the ending.
4. **"I" am the only one who is different or weakest** (no power, I sink, I never won a game), and **that weakness
   is secretly the strength** that saves everyone at the end. This is the core of the format.
5. **Someone I love** (mom, dad, best friend) **is taken or in danger by 15-40 s.**
6. **A villain with a face**: troll, giant, monster teacher, the mayor.
7. **Escalation**: helpers fail one after another; a counter or clock ticks.
8. **A big twist** at ~75-80%: the hero is the real villain, the stranger has mom's eyes, the rule was never what
   everyone thought.
9. **An action climax** won with the weakness / loophole (action, not talking).
10. **Last line: a callback, a new mystery, or a cliffhanger** ("Part 2 coming", a counting that never ends).
    Never a moral.

## 3. The rule (the premise)

Open with one of these, and **mix them across videos** (don't always use the same one): **"In this town,"**,
**"In this world,"**, **"In my world,"**, **"In my town,"**, **"In this city,"**, **"In this tower,"** (or any
place), or straight into the world ("We never stop running."). Then the rule.

**The rule's effect must be visible and animatable.** Check it against what the engine can show
(`bounce/STORY_PIPELINE.md`; the main kinds):
- falls, launches, drops from the sky, sinking into the floor, popping out of the floor, flying
- a body growing wider (belly), poofing into a creature and back (turkey, pigeon, bugs, beetles, fireflies), bug
  spots/antennae/wings on a person
- crowds that follow a leader, appear, copy an action or leave one by one
- giant creatures (the Gatekeeper), counters and signs, sparkles and flashes when the rule fires
- 20+ faces (shock, joy, cry, scream, love, dizzy...), poses, pointing, waving, hugs, high fives
- props held or placed (phone, controller, pizza, bike, cookie jar, lamp...), sitting, eating, riding, sleeping
- places: school front/hallway/cafeteria, house driveway, bedroom, dining room, park, playground, doctor's office,
  North Pole, a maze, and a plain Roblox baseplate

If the idea needs something not on this list, say so with the script: it can either be built first (Claude can add
sets, props and verbs to the engine) or the line can be changed.

A good rule passes six tests:
- **Concrete:** a known thing becomes real (a game, an object, a job, a saying). Picturable in one second.
- **Deadly or forever** (cartoon style): eaten, turned to stone, gone forever. Social-only stakes are weaker.
- **Visible** on a body, creature or sign.
- **Status at stake:** it sorts people into winners and losers.
- **Unfair to me:** the narrator starts on the losing side.
- **Has a loophole** that sounds like trivia early and wins the climax.

**Kid-safe:** cartoon peril only. No gore, no blood, no realistic weapons on people, no real tragedies.

## 4. Beat map (times for ~110 s; scale to the length)

| time | beat | what happens |
|---|---|---|
| 0-2.5 s | hook | "In this world / my town... [rule]." First picture: a wide shot of the whole world with the rule happening, then straight to faces. |
| 2.5-15 s | world | 2-4 examples, one joke and one picture each. |
| 15-25 s | me | "I'm the [losing end]." One sight gag. A best friend in one line. |
| ~25-30 s | loophole | The second rule, said like trivia, with its own picture. |
| 15-40 s | loved one | Someone I love is taken or in danger. |
| 35-55 s | first try | "So I..." it goes wrong. |
| 55-80 s | escalation | The villain moves; helpers fail; a counter ticks. Something changes every 8-10 s. |
| ~80-88 s | reveal | "That's when I realized..." |
| 88-100 s | climax | The loophole fires. Fast action shots. |
| last | button | A concrete callback to the start. Hard stop. |

For 30-60 s: one world example, no helper montage, reveal optional. Keep the hook, the loophole and the callback.

**Writing rules**
- One sentence = one or two pictures. If blocky characters can't act it out, cut it.
- Sentences of 4-12 words. Exact numbers ("212 crushes", "one bite").
- Never more than two "list" sentences in a row before something happens.
- Four named characters at most.
- End on the last word. No moral, no "follow for more".
- Original characters and stories only. Never copy another creator's script, names or channel.

## 5. Why it works

Shorts get pushed when people stay instead of swiping and watch to the end (or again). First 2.5 s: the rule and
its consequence on screen, understandable with the sound off. By 40 s: it's personal (me losing, someone I love at
risk). Middle: a new picture every second, a twist every 8-10 s. End: the loophole wins and the last line calls
back the start, so a replay feels seamless.

## 6. Ideas

1. **Brainstorm 30, throw away the first 15.** The first ones are what everyone else thought of (floor is lava,
   freeze tag, "every lie makes you shorter"...).
2. **Start from a world system:** everyone is born with a power, the sea picks your power, the whole world spins,
   a tower where food comes down floor by floor, everyone walks on water, a monster plays one kid a year.
3. **Flip it: "everyone can X, except me"**, and make that weakness the thing that saves the day.
4. **Make it real** with deadly stakes, a villain with a face, and someone I love (mom, little brother, a baby).
5. Two side lanes that also go viral: a **silly trend joke** (a trending toy or game becomes a town rule) and a
   **short romance** (30 s, one place, one awkward moment).

Before pitching, search YouTube for the idea (a few phrasings) if you can, and drop anything already made.
Pitch the top 3 with the 60-second test: (a) first sentence, (b) first picture, (c) who is in danger by 40 s,
(d) the loophole, (e) the last line. Let the user pick.

**Scorecard** (0/1/2 each, 22 max; write at 15+):

| # | question | 0 | 1 | 2 |
|---|---|---|---|---|
| 1 | Concrete? | needs a paragraph | a stretch | one picture |
| 2 | Deadly or forever in sentence 1-2? | social only | implied | stated |
| 3 | Rule visible in the first frame? | a kid standing | after 2 s | frame 1 |
| 4 | Loophole by 30 s, used at the climax? | none | a catch | yes |
| 5 | Villain with a face? | none | a force | a character |
| 6 | Loved one at risk by 40 s? | no | emotional | physical |
| 7 | I'm on the losing end, in the way that wins? | no | mildly | exactly |
| 8 | Reveal at ~75-80%? | none | small | reframes it |
| 9 | Action climax? | talk | some | action + one line |
| 10 | Ending? | moral | an image | callback to the start |
| 11 | Can the engine show it today? | no | one new thing | yes |

## 7. Titles

Offer three, in these styles: a short sad or scary line + emoji ("Nobody Else Could Swim 😰", "The Last Guardian
🪽"), the rule itself ("In my world, losing a game means death…"), a one-line mini story ("I healed one burned
hand. They sold me for 10 silver."), or a question ("What will happen to her?"). Mix the opening words too.

## 8. Output

Save to `scripts/<slug>.md`:

```
# <Title>
length: 60 s | words: 258
rule: <one sentence with its consequence>
loophole: <second rule> -> <how it wins>
cast: I (<name> = <character>), <friend>, <loved one>, <villain>
score: <n>/22

## Script
<the full narration, one paragraph>

## Pictures
| sentence | objects | places | actions | engine has it? |
```

Then give the user just the title and the script text, and ask if they want it made.

## 9. Check before showing

- [ ] Opening words are varied (this town / this world / my world / my town / a place), not the same as last time.
- [ ] A whole world rule, an underdog hero whose weakness wins, a villain with a face, someone loved at risk.
- [ ] First sentence 12 words or fewer, with the consequence.
- [ ] Every sentence's objects, places and actions are in the Pictures table, and the engine can show them (or
      they're flagged "to build").
- [ ] Word count within 5% of the budget.
- [ ] Loophole planted and paid off. Last line is a callback, not a moral.
- [ ] Kid-safe, original names, no real brands or creator names.
