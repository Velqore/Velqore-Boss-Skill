# Sample 09: words with a voice

A 60-second edit of one spoken love letter. A man at a desk in the dark, white words that appear with his breath. Nothing else.

Third-party reel of an actor reading a love letter at a "Letters Live" evening, with moving words. Voice, picture and letter belong to their owners. It is here for study. Footage, characters, voices and logos belong to their makers. The clip itself and pictures from it are not included here.

| File | What it holds |
|---|---|
| `spatial.json`, `PROMPTS.md` | the key shots as spatial prompts, and the same as text for a video model |
| `measured.json`, `edit.json`, `sound.json` | numbers for every shot, every cut and every spoken line |

## The rhythm

3 shots in 60 s: cuts at 14.3 s and 33.3 s, seen by eye. The decoder found none, because almost the whole picture is black and hardly changes at a cut; `measured.json` therefore lists one shot. -14.6 LUFS with a range of 5.5. Speech fills 88 % of the time, 1.4 to 4.1 words a second. At 1 of 3 cuts the bass rises by 10 dB or more, at 1 the highs by 15 dB or more. The two changes of picture size (near 15 and 32 s) happen on black, so the cut finder misses them.

## Why it holds you

1. **The voice is the film.** Text only follows it. Pauses stay empty.
2. **The next word is already there, but dark.** You read ahead a little and wait for the voice to light it.
3. **Wide spacing and small capitals** look like whispering. Big letters would shout.
4. **Two picture sizes only.** The film goes close when the letter gets intimate (15 to 32 s) and back out when it gets funny.
5. **Words change place** (left, middle, over the hands), so the eye keeps walking through the dark.

## Captions

Capitals, letter space about 12 % of the size, two lines at most, 45 to 62 % of the height. Each word goes from about 15 % to 100 % in 8 to 10 frames, then the whole group fades.

## Transitions

Two hard cuts in size, both in the middle of a phrase: the words keep their place on the screen while the man jumps closer. That hides the cut. Groups of words breathe in and out.

## How it was probably made

| Finding | Evidence | Sure? |
|---|---|---|
| Black background is the original stage, made darker | the desk light falls off naturally | medium |
| Word-by-word opacity animation with glow | identical fade on every word | high |

## Take, leave, beat

**Take**

- Next word as a dark ghost.
- Letter-spaced small capitals for intimate text.
- Leaving pauses empty.

**Leave**

- The performance itself: no cloned voices, no borrowed readings.
- Words over the face.

**Beat**

- Draw what the words mean around them, as one line that never breaks.
