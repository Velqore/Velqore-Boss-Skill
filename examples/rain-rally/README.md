# Rain Rally

A game for one thumb. The village has no water. Thor throws lightning, you are Indra: tap when the ring closes and send it back. Every return brings rain, and the river itself is the progress bar.

![Rain Rally](preview.webp)

**Play:** `python3 -m http.server -d examples/rain-rally 8000`, then open `http://localhost:8000`. Or make one file that opens anywhere, also on a phone without internet:

```bash
node studio/onefile.js examples/rain-rally/index.html rain-rally.html
```

Tap, click, space or enter. Escape or P pauses; sound, easier timing and less shaking are in the pause menu.

| File | What |
|---|---|
| `index.html` | the game. All numbers a player feels stand in `TUNE` and `TIER` at the top |
| `sprites.js` | characters and backgrounds, drawn by the same code as the film `examples/rain-pact/` |
| `assets/` | made with `node studio/sprites.js examples/rain-rally/sprites.js examples/rain-rally/assets --scale .5` |
| `playtest.mjs` | plays it with real taps: new player, good player, somebody who hammers, twelve fresh starts, five screen shapes |

**What it teaches** (the reasons are in `references/games.md`): one verb; the first ball waits for you; one new kind of ball each round; a rest between rounds; the next balls are slower after a mistake; one swing for each ball; every hit goes through one `feedback()`.

**Measured:** a perfect run takes 54 seconds and 27 returns. Hammering the screen loses in 9 seconds. **Not known:** whether it is fun, how it sounds, how fast it runs on an old phone. That needs people.

The two are partners here. Nobody is hurt, and both win.
