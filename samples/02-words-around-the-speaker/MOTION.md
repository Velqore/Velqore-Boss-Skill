# Sample 02: captions, motion, transitions, sound

30 frames a second. "f" = frames.

## Caption writing

- One to four words at a time, cut where the breath is, not where the line is full.
- The sentence is a question first, then a promise, then a list. Every caption group ends on the noun.
- Function words stay small or maroon. Nouns and verbs are cream. One word in about eight is really big.
- Four letterforms, each with one job: condensed giant (hook), square block letters (speech), marker handwriting (what you do yourself), typewriter labels (list).

## Caption motion

| What | Timing | Recipe |
|---|---|---|
| Giant word behind the head | fades up in 4 f, stands 9 f, dissolves in 5 f from the top left as growing dots | `bigWord('JAHAAZ?!')` in `engine/type.js`, `.userData.set(rise, dissolve)` |
| Word thrown from the side | slides 15 to 25 % of the frame in 5 to 6 f with blur, slows down hard, letters straighten one after another | `phrase()`, small voice; for a slide give the row `dx` over time |
| Colour travels through a word | half of the letters turn cream while the word is spoken | second row on top, clipped |
| Words on an arc | letters sit on a circle around the hands, key word 3 times larger | draw each letter with its own rotation |
| Word in a glass pill | shirt bends behind it, 8 f in, 6 f out | `engine/glass.js` for 3D, or a scaled copy of the picture inside a rounded shape |
| Words lying on paper or road | same perspective as the surface, their shadow is part of it | make them planes in the scene, not overlays |
| Letters stretched up | each letter grows from flat to full height, 1 f apart | accent voice in `phrase()` |

## Transitions

| At | What happens | Frames | Ours |
|---|---|---|---|
| 0.00 | the film starts out of focus and snaps sharp | 3 | `fx.focusIn` |
| 2.57 | cut into a picture that is still turning and blurred, it settles at once | 6 to land | `fx.focusIn` plus a camera roll |
| 3.77 | no cut: the camera tilts, old words fly away, new ones stay | 10 | move the camera, keep the set |
| 5.17 | hard cut back on a consonant, out of focus for 5 f | 5 | `fx.focusIn` |
| 7.50 | bars close, cut inside the bars, bars open during a 2.7 s pull out | 8 in, 40 out | `fx.bars` |
| 11.50 | blur in place, ring of dots, same shot goes on | 6 | `fx.focusOut`, `fx.ring` |

## Effects on the picture

Ring of dots from the chest (pulse), small 2 by 2 checker squares that hop next to words (attention without meaning), a light sweep that prints words, glowing spark that runs along letters, long soft shadows of letters that hang above a page.

## Sound

- 11 of 17 visual events have a bass bump at least 10 dB over the usual level within 0.2 s; 10 of 17 a bright flick of 15 dB or more.
- Big events get both. Small words get only the bright flick.
- Air rises before a cut and spreads wide behind it.
- Voice stays on top: loudness hardly moves (range 2.3).
