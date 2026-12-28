# Voices of sample 01

Measured from the mix, so music leaks into the numbers. The "how it is played" column is read from pitch, pace and the drawn faces, not from listening. We describe the performance and cast a free voice for it. We do not copy anybody's voice.

| Role | Pitch, range | Pace | How it is played | Cast in our tool |
|---|---|---|---|---|
| Narrator (the friend with the camera) | 100 Hz, 9 semitones | 3.0 words/s | dry, warm, close to the microphone, never laughs at his own joke; falls at the end of every line | `storyteller` |
| Hero | 138 Hz, 15 semitones | 2.9 words/s | eager, a smile in the voice, rises at the end | `young-man` |
| Hero, six years later | 178 Hz in the call, 24 semitones | 1.8 words/s | stretched vowels, lazy; one real scream at the end | `tired-man`, rate -10 for the call |
| Mother | 140 Hz, 11 semitones | 3.1 words/s | quick, final, no discussion | `mummy` |
| Father | 118 Hz, 8 semitones | 2.1-2.9 words/s | flat, tired of asking | `tired-man`, pitch -14 |
| Grandmother | 261 Hz, 16 semitones | 2.5 words/s | climbs with every word, stick on the floor as punctuation | `dadi`, pitch +20 |
| Child | 260 Hz, 14 semitones | 1.8 words/s | crying that checks its own effect | `kid` |

## Timing tricks worth stealing

- **0.4-0.5 s of silence before the turn** (22.2, 26.0, 46.1 and 47.8 s). The music stops too.
- **One short word after a long line.** Eight words build it up, one word knocks it down.
- **The same short sentence returns three times** with another speaker each time. The third one is the joke.
- **Loudness stays level.** -14.1 LUFS with a range of 4. Jokes land by contrast in pace, not volume.

## A line sheet you can copy

```json
{"cast": {"narrator": "storyteller", "boy": "kid", "dadi": "dadi"},
 "lines": [{"id": "n1", "who": "narrator", "say": "हर घर में एक चाबी होती है...", "show": "Har ghar mein ek chaabi hoti hai...", "key": ["chaabi"], "gap": 0.22}]}
```
