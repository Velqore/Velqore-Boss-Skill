# Sample 04: captions, motion, transitions, sound

30 frames a second. "f" = frames.

## Caption writing

- Text only appears for words that carry the idea. The rest is just heard.
- Two sizes and one change of font: a serif word marks the abstract idea (success, goal).
- Text at chest height in close shots, beside the mouth in profile, at two corners of the picture in the album.
- Lists are numbered 01, 02, 03 and filled while he speaks. The empty rows are visible from the start, so you wait for them.

## Caption motion

| What | Timing | Recipe |
|---|---|---|
| Word by word | grey ghost 4 to 6 px low, white and in place after 4 f | small voice in `phrase()` |
| Underline | glowing line draws from left to right in 8 to 10 f, thick in the middle, starts with the word | row option `u: '#5FE3FF'` |
| From the mouth | a small triangle leaves the lips, words follow behind it | `fromMouth()` |
| Big word behind the head | fades up in 5 f, glow stays | `bigWord()` |
| Outlined word | only the contour, for the word that is not the point | stroke instead of fill |

## Transitions and effects

| At | What happens | Frames | Ours |
|---|---|---|---|
| 0.00 | punch out: 28 % closer, then wide | 10, fast first | `fx.punch` |
| 1.45 | person dims to 15 %, glass card swings in from a steep angle | 8 | `fx.dim`, card as a plane with `rotation.y` |
| 5.05 | card goes out of focus, neon line draws over it | 6 + 40 | `rack()`, line as in the underline recipe |
| 7.23 | hard cut to profile on a high hit | 0 | |
| 9.15 | frame closes to a disc and rolls to the left edge | 8 | `fx.windowTo(…, [cx, cy, w, h, r])` |
| 13.95 | overexposure: 3 f up, white, 4 f down | 8 | `fx.flash` |
| 14.95 | the full frame shrinks into a photo album | 6 | `fx.windowTo`, or a real phone in the scene |
| 15.90 | swipe to the next photo with blur | 5 | `fx.whipOut` inside the window |
| 17.95 | photo becomes a pill, a dot, nothing; white turns to black | 8 | `fx.windowTo` to a small window |
| 19.10 | map ride: the camera turns with the arrow, long motion blur in the curves | 45 | camera behind the arrow on a curve, `fx.whipOut` in curves |
| 21.05 | trophy grows out of the arrow and swallows it | 9 | `back()` on scale |

## Sound

- Bass does the work: 9 of 15 events are 10 dB or more over the usual level under 120 Hz, 11 of 15 also open up to the sides.
- Loudest changes: the flash, the shrink into the phone and the trophy. Those are the three turns of the story.
- Ticks for rows and numbers, a rising tone under the climbing line.
