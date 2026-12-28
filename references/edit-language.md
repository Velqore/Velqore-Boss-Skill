# Edit language: captions, transitions, effects, sound

Learned by measuring samples 02, 03 and 04 frame by frame, and used in `examples/dadi-ka-sawaal-1`. We do not know the view numbers of those clips. What follows is craft that keeps eyes busy and minds clear, not a promise of reach.

Contents: five rules, captions, transitions, effects, sound, a plan for 25 seconds, checklist.

## Five rules

1. **One thing moves the eye at a time.** Word, object or camera. Never all three.
2. **Accelerate, cut at top speed, brake in the same direction.** 4 to 6 frames in, 6 to 9 frames out.
3. **Words belong to the shot.** They stand on, behind or beside something, and they leave with the cut.
4. **One accent colour per idea.** If two things glow, none does.
5. **Break your own pattern once.** One inverted picture, one silence, one shot without text. In the middle or right before the point.

## Captions: three voices

`engine/type.js`. Every sentence is split into small (grammar), ACCENT (the one word to remember) and hand (feeling).

```js
import { script, leaveWith, draw } from '/engine/type.js';
LK.captions = false;                                       // switch the normal captions off
const TY = [
  ...script(TL, 'g3',                                      // line id; each part is one group on screen
    [[['s', 'Phir'], ['A', 'JUNG', { size: 270, col: '#FF5A3C' }], ['s', 'mein,']], { y: 1392 }],
    [[['A', 'HORMUZ'], ['s', 'ka raasta'], ['h', 'atka!']], { y: 1392 }]),
];
leaveWith(TY, [t1, t2]);                                   // cut times
return t => { ...; return x => TY.forEach(p => draw(x, p, t)); };
```

- Every word shown takes the next spoken word, so timing is automatic. `['-', 'word']` or `~word` passes over a word that the picture already shows. **Show a thing once:** as an object or as text, not both.
- Row options: `size`, `col`, `u` (glowing underline), `dx`, `n` (one shown word for n spoken ones). Group options: `x`, `y`, `w`, `rot`, `al`, `out`, `drift`.
- Size steps 1 : 1.5 : 3. At 1080 wide: small 70, hand 120 to 140, accent 190 to 270.
- One accent for each group, at most one group for each second.
- Keep groups between 0.10 and 0.82 of the height and off faces. Over a map of India pass the text box to `guardIndia`.
- Read the captions once more for spelling. Two of our three samples have mistakes in big letters.

Other caption ideas from the samples: `bigWord()` behind the actor, `fromMouth()`, words lying on a table or road (make them planes), numbered rows that fill up, a typed question in a comment box as the last request.

## Transitions: which one and why

`engine/fx.js`, used in `LK.post = (x, cv) => ...`. All take k from 0 to 1.

| Use it when | Function | Frames |
|---|---|---|
| we go somewhere else | `whipOut` then `whipIn`, same direction as the journey | 4 + 7 |
| we go into something | `zoomBlur` towards the thing | 5 + 8 |
| the thought changes, the place stays | `focusOut`, `focusIn` | 4 + 8 |
| a chapter closes | `windowTo` down to a dot | 6 to 8 |
| the world was only a picture | `windowTo` or a real phone in the scene | 6 to 14 |
| truth, shock, result | `flash`, at half strength | 3 + 4 |
| danger, slowness, film | `bars` close and open | 5 to 12 |
| a hit | `punch` or `shake`, small | 7 to 12 |
| a pulse from an object | `ring` of dots | 12 to 16 |
| none of these | hard cut on a sound | 0 |

At most three kinds in one film, plus hard cuts. **A map of India never gets a whip or a zoom:** they cut or mirror it. Use `focusOut`.

## The frame inside a frame

The strongest trick in sample 04, done in 3D: the camera starts so close to a phone that its screen fills the frame, and the screen shows the last picture of the shot before. Pull back, and the film was on a phone all along.

1. Render the last frame before the cut: `run.js still <film> <dir> 1 <time>`, save it as `assets/match.jpg`.
2. Camera distance at the start = picture height / 2 / tan(fov / 2).
3. For the first 14 frames draw the picture once more over the screen, fading out, so that the grade does not jump.
4. Then use the screen: swipe to the thing you really want to show.

## Sound of the edit

`soundkit.py`: `cut(t, size)` is a rush of air up to the cut, a soft thump under 110 Hz on it and a wide tail. `rise(t0, t1)` leads into a result.

- In the samples 30 of 51 visual events have a bass bump of 10 dB or more within 0.2 s, and 35 of 51 a bright flick of 15 dB or more.
- Cuts get bass. Accent words get only a small bright touch. Letters and numbers get ticks.
- Take the music away 0.3 s before the most important word (`hole`).
- Keep it soft. Our own limit: no moment more than 11 dB over the average.

## A plan for 25 seconds

| Time | Job | From the samples |
|---|---|---|
| 0.0-0.3 | something is already moving | 02 starts blurred, 04 starts too close |
| 0.3-2.5 | the question, as a face and one giant word | 02 |
| 2.5-4.5 | second character or a surprising answer | |
| 4.5-9 | explain with one object at a time | 04: every sentence becomes a thing |
| 7-9 | the dark moment, colour drains | 03: the page turns black |
| 9-16 | the journey and the number | 04: road with numbers |
| 16-22 | what it means for you, a joke | |
| last 3 | one request, one example of what to write, back to the first frame | 03 ends with a word to comment |

Something new about every second, a new place every two to four, and at least one shot where nothing happens for 0.4 s.

## Checklist before rendering

- [ ] Can you say the film from the accent words alone?
- [ ] Is the first frame a picture you would stop for?
- [ ] Does every cut have a sound, and does the picture move the same way before and after it?
- [ ] No text over a face, over India, or left over from the shot before?
- [ ] One accent colour in each shot?
- [ ] Draw frames -3, -1, 0, +1, +3, +6 around every cut and look at them in one sheet.

## Impact frames (samples 12 and 15, used in `examples/rain-pact`)

1. Two smear frames towards the hit. The contact itself is not shown.
2. Two to five pictures in pure black and white: positive, negative, positive. Each one is a **new** drawing: the star is bigger, the cracks are longer.
3. The colour returns with the damage already done: rock in pieces, hole in the clouds, ring in the air.
4. .5 to .8 s in which almost nothing moves.

**Flicker:** full-screen black and white on every frame can trigger seizures. Hold each drawing for two frames and stay at three full flashes in any second or less.

## Cut on a grid (sample 13)

120 BPM: one beat is .5 s, 12 frames at 24 fps. Lengths of 4, 5 or 6 beats for quiet scenes, 3 for action. Write the music to the same grid (`examples/rain-pact/sound.py`: `at(beat)`).

## One tool explains everything (sample 14)

Choose one object that can point, measure, cover, fall and carry the name of the channel. Turn the most abstract sentence into one gesture of that object. End on its badge, then on the first picture.
