# Making a game

"Make me a game" is a complete request. Pick a good idea, build it, play it, and only then hand it over. The worked example is `examples/rain-rally/`: one HTML file, one thumb, 54 seconds for a perfect run.

Learned from seven outside collections (credits in `toolbox/README.md`), then tested on our own game. When you need more on one topic: `python3 toolbox/toolbox.py find "..."`.

**Contents:** 1 Idea · 2 Loop and difficulty · 3 Feel · 4 Numbers · 5 Look · 6 Code · 7 Playtest · 8 Score it · 9 Hand over

## 1. The idea: a feeling, a verb, a place

1. **What does the player get to feel?** Not a list of features. "I am the one who brings the rain back."
2. **One verb** that is still nice the hundredth time: return, dodge, stack, cut, throw. A second verb only when the first one is good.
3. **What fights the verb?** Without something that can go wrong there is no tension.
4. **Why this and not the usual one?** Mash two far things together (tennis + thunderstorm) or take a picture that will not leave your head. Offer the best idea and one wildcard, as with films.
5. **The world shows the progress.** A river that fills beats a progress bar. Ask of each number on the screen: can the picture say it?

Write one question the first version must answer, for example "is waiting for the ring exciting?" If the answer is no after a fair try, change the idea, not the paint.

Our film casts are ready-made game characters: `studio/cast/`, `studio/objects/`. See section 5.

## 2. Loop and difficulty

- **The 30-second loop:** act, the game answers, something is better than before, again. If act and reward never meet a use for the reward, the loop is open.
- **First minute:** goal, control and first success, without a wall of text. One line on the start screen, then the game teaches: in Rain Rally the first ball stops in the air and waits for the first tap.
- **Teach where failing is cheap, then test under pressure.** One new thing per round, announced in five words ("Gold ones stop in the air").
- **Sawtooth, not a ramp.** Harder within a round, a short rest, then a little easier than where the last round ended. Twice as hard in one step is a cliff, five equal rounds are boredom.
- **Mercy after a mistake.** The next three balls are 12% slower. Nobody notices, everybody stays.
- **Failure says why, and the next try starts at once** (ours: one tap, 50 ms). "You were early: let the ring touch the ball."
- **Three failures in a row** need help or another way through, never the same wall again.
- **One peak worth telling somebody about.** Plan it like the pattern break in a film.
- **A stopping point and a reason to go on:** a clear end, then an endless mode or a best time.

## 3. Feel: why a hit feels like a hit

Every good action has four beats: **wind-up, action, impact, rest**. Know which one is missing before you add effects.

| Action | Wind-up | Action | Impact | Rest | What makes it |
|---|---|---|---|---|---|
| hit with a weapon | 2-4 frames | 1-3 | 3-5 | 5-10 | the freeze |
| shot | 1-2 | 1 | 2-4 | 3-8 | the hit mark |
| jump | 1-3 | 1-2 | on landing 2-4 | 2-5 hang | the slow top of the arc |
| pick up | 0-2 | 1 | 3-5 | 1-3 | the thing flies to you |
| being hit | none | 1 | 3-8 | 5-15 | a moment of safety, visible |

(60 frames a second.)

**One door for all effects.** Write `feedback(tier, x, y)` and let nothing else shake, freeze or sparkle. Then sizes stay in proportion and big moments stay big.

| Tier | Shake (trauma) | Freeze | Bits |
|---|---|---|---|
| small | .10-.20 | none | 6-10 |
| middle | .30-.50 | .04-.06 s | 12-24 |
| large, rare | .70-1.0 | .10-.15 s | 20-40 |

- Shake = trauma squared x a sum of sines, falling back in real time. Shake the camera, never the player's body or the place where a ball is counted.
- The freeze stops the game clock only. Bits, shake and sound go on, and a tap during the freeze still counts.
- The first visible answer comes within 50 ms. Over 100 ms feels broken.
- Two hits 30 ms apart must come to rest again. Test it.
- Sound follows the player: each good return in a row plays the next note up. **Our rule: soft sounds, no bangs.**
- Always offer *less shaking and flashing*, and start with it on when the device asks for less motion. Never more than three flashes a second.

## 4. Numbers that work

| What | Start with |
|---|---|
| timing game: perfect / good before / good after | 55 / 150 / 130 ms; easier mode x 1.5 |
| jump height / time to the top / fall gravity | 3.5 tiles / .35 s / 1.8 x rise |
| jump still allowed after the edge / pressed too early | .10 s / .10-.15 s |
| short tap jump | 30% of the full jump |
| top speed reached in | .05-.10 s, in the air .65 of that |
| camera follow | `1 - exp(-rate * dt)`, rate 5-12, never a fixed share per frame |
| look ahead of the player | eased, so it does not whip when turning |
| gaps on the main path | one tile less than the measured reach |
| finger target | 44 px or more, away from the screen edges |
| slowest phone you support | 60 pictures a second: 16.7 ms for everything |

Put every number a player can feel into one object at the top (`TUNE`). Change one at a time, then play.

**Hammering the screen must not win.** One swing for each ball. Our first version let a bot that hammered blindly return 32 balls a minute; the rule costs one line.

## 5. The look

- **Drawn 2D characters:** write `sprites.js` with clips made from poses, then
  `node studio/sprites.js examples/rain-rally/sprites.js out/assets --scale .5`. It cuts, packs and lists every picture, and says when an arm leaves the frame. The cast and the set of a film become the game's, and the game looks like the film.
- **3D objects:** `node studio/export.js <object> out/<name> --game`: light copies, a collision shape, sprites from eight sides. Worked example: `examples/mini-game/`.
- **Silhouette first.** At play size, tell player, danger and reward apart in one second, also without colour. Give the story object the one bright colour.
- **Screens:** the stage fills any shape. Mirror the background at the sides and the top, keep the play area whole, darken what is not important.
- **Effects belong to an event.** Brightest things: at most two. If everything glows, nothing does.
- Words are HTML over the canvas, not painted into it: sharp, readable aloud, translatable.
- Record where each picture and sound comes from. Stores ask about AI-made content.

## 6. Code

- One clock for the rules, in fixed steps (120 a second); drawing happens when the screen wants it. Never move by "per frame".
- **Clamp the time step on both sides:** `clamp((now - last) / 1000, 0, .05)`. The first frame can carry an older time than your script. It gave us a game that froze on some starts and not on others; only starting it again and again showed it.
- A tap counts at the time of the finger (`event.timeStamp`), not at the next picture.
- Actions, not keys: `tap` comes from a finger, the mouse, space or enter.
- Things that fly know when they started and when they arrive; their place is worked out from the clock. Then freeze, pause and tests are exact.
- Pause when the tab goes away. Saving may fail (private window): wrap it.
- Sound starts with the first tap, because browsers insist.
- `node studio/onefile.js game/index.html game.html` puts everything into one file that opens on a phone without internet.
- Bigger than one file? `toolbox/gamedev-skills/router/SKILL.md` picks the engine guide (Phaser, Godot, Unity, Unreal, Roblox ...). Look up the version you have installed: these guides age.

## 7. Playtest like somebody who has never seen it

Write a small bot that uses **real taps and keys**, reads the state and never changes it. `examples/rain-rally/playtest.mjs` is the pattern. It must cover:

1. start with a key and with a finger, **twelve fresh starts in a row**
2. do nothing at first; do everything too early; hammer
3. one success, one failure with its reason, the end by losing, the end by winning, and the restart after each
4. pause and go on; leave the tab
5. four or five screen shapes, including 1024 x 600 and a phone held sideways
6. page errors and missing files

Then **look at the pictures**. Passing checks do not see a character cut off by the edge, three moons in one sky or a word on top of a bright moon. All three happened to us, with every check green.

A result that surprises you is a lead: "0 returns in 60 seconds" was not a success against hammering, it was a newcomer stuck for ever on the first ball.

## 8. Score it honestly

0, 1 or 2 points each, with what you saw as the reason. Never score a game nobody has played.

| Feel (14) | Worth playing (12) |
|---|---|
| answers at once | the loop closes |
| clear what happened | five minutes hold up |
| hits have weight | understood in a minute |
| rhythm of tension and rest | failure is clear and quick |
| reward fits the effort | "one more" |
| no dead time over half a second | one moment to tell about |
| no noise that hides things | |

Feel: 12 and more is alive, 9-11 needs one or two repairs, under 9 fix it before adding content. Worth playing: 10 and more, show it to strangers. Fix the lowest line first. Avoid "fun", "engaging", "balanced": say what the player does and what follows.

A bot cannot tell you if it is fun. Say so, and ask the owner to play it.

## 9. Hand over

The file, what the goal is, the controls, what was tested on which screens, what was not (sound was not heard, no real phone), and one question: what felt wrong?

**Money, if it ever comes to that:** sell looks, not power. Real prices, odds shown, no countdowns on things that never run out, no begging friends, limits for children, cancel in two clicks. The checklist: `toolbox/hermetic-gamedev/plugins/monetization-ethics/`.

**Publishing** on itch.io, Steam or a store needs a clear yes from the owner for that exact page, like every post.

**Gods, real people, real tragedies:** the house rules hold in games too. Indra and Thor play together in ours; nobody is hurt.
