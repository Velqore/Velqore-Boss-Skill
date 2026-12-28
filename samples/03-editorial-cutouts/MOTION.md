# Sample 03: captions, motion, transitions, sound

30 frames a second. "f" = frames.

## Caption writing

A sentence is split into three parts and each part gets its own voice:

```
you know what real        small, dark, lower case        the build-up
AURA                      big, bold, accent colour       the point
        is                handwriting, slanted           the breath after it
```

- The big line has one to three words. It is always the thing you should remember.
- Lines sit so tight that they touch: line distance about 0.9 of the letter height. The handwriting overlaps the foot of the big word. That overlap makes three fonts look like one drawing.
- Size steps: small : hand : big = 1 : 1.4 : 2.5 to 3.
- Next to the object, never on it. Head room above the figure, or the cloud below it.

## Caption motion

| What | Timing | Recipe |
|---|---|---|
| Small words | each word appears at about 40 % strength, slightly low and blurred, 1 to 2 f before it is spoken; full after 4 to 5 f | small voice in `phrase()` |
| Key phrase | letters rise out of a soft mask at the base line, left to right, about 0.7 f apart, 8 to 10 f in total; the lower edge stays lighter | accent voice in `phrase()` |
| Handwriting | fades in from the left, slightly turned | hand voice in `phrase()` |
| After that | text and picture drift together, 1 to 3 % in the whole shot | `drift` in `phrase()` |
| Leaving | nothing fades out alone, the whole page leaves | `leaveWith(phrases, cuts)` |

## Transitions

| At | What happens | Frames | Ours |
|---|---|---|---|
| 0.00 | the page flies up half a frame and brakes | 5 fast, 15 slow | `fx.whipIn(…, 0, 1)` |
| 1.73, 7.67 | hard cut, the new picture is already moving | 0 | start the camera move before the cut |
| 4.13, 13.87 | page slides sideways, old one leaves, new one arrives | 3 + 6 | `fx.whipOut`, `fx.whipIn` with the same direction |
| 5.70 | page speeds up upwards, cut at top speed, brakes | 5 + 7 | the same with `0, 1` |
| 6.60 to 7.10 | everything around the phone turns 60 degrees, words are dragged along, the screen changes at top speed | 15 | rotate a group, swap at the fastest frame |
| 9.47 | cream to black with a zoom that lands | 0 + 10 | `GD` and light change on the cut, `fx.zoomBlur` |
| 11.73 | light grows in the figure until it is as bright as the next page | 22 | `fx.flash`, slow |

The rule under all of them: **accelerate, cut at top speed, brake in the same direction.** Nothing starts or stops dead.

## Sound

- 10 of 19 events carry a bass bump of 10 dB or more, 14 of 19 a bright flick of 15 dB or more. Slides also spread to the sides.
- Key phrases get a flick, never a boom. Cuts get the boom.
- Before the black page the bass drops out. On the last page there is nothing for 2 s.
