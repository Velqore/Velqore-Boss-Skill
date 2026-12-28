# Voices and sound

## Cast

Presets are in `voices/cast.json`: `gora`, `storyteller`, `crime`, `aura`, `young-man`, `tired-man`, `kid`, `mummy`, `dadi`, `newsreader`. All are free text-to-speech voices with a performance added on top: wider melody, lifted key words, throat size, an old person's shake.

```json
{"gap": 0.16, "cast": {"narrator": "storyteller", "dadi": "dadi"},
 "lines": [{"id": "d1", "who": "dadi", "say": "ख़बरदार! काम आएगी!", "show": "Khabardar! Kaam aayegi!", "key": ["khabardar"], "rate": 6, "gap": 0.45}]}
```

- Write `say` in the script the voice reads best: Devanagari for Hindi, English words in Latin letters. `show` is what the caption prints, with the same number of words. `_` swallows one.
- `python3 scripts/speak.py <film dir>` writes `voice.wav`, `timeline.json` (every word with its time) and `mouth.json` (lip movement per speaker). Give line ids to redo only those.
- Numbers as words in `say`, as digits in `show`.
- Gora speaks 240-260 words a minute. A storyteller 150-180. Leave 0.4 s before a punchline.
- Say follow or subscribe in the last line, in character, in under two seconds.
- Do not imitate a real person's voice without their agreement. Say in the description that the voice is AI.

## When the voices sound like a robot

Two ways to make voices. Start with the free one for tests, use the second one for anything that gets published.

| | `speak.py` | `take_voice.py` |
|---|---|---|
| Source | free voices, line by line | one recording of the whole scene: a person, or a voice engine that can act |
| Emotion | our own melody on top, sounds alike in every line | real changes: whisper, laugh, fear, pride |
| Measured on the same episode | pitch moves 4 to 6 semitones from line to line | 10 to 11 semitones |

`python3 scripts/script_style.py voice <film dir>` prints the whole scene with its feelings, ready to paste into such an engine.

How we made `examples/dadi-ka-sawaal-1` sound alive:

1. **Give the engine the whole scene, not single lines.** Characters then answer each other.
2. **One feeling before every line, in English, in square brackets:** `[whispers dramatically]`, `[laughs]`, `[suddenly serious]`, `[panicking]`, `[relieved, laughing]`. Change it on every line. Two in one line work as well.
3. **Write for the ear:** short exclamations ("Haaye Ram!", "Arre!", "HAIN?"), questions that the next line answers, no "..." except for one planned pause.
4. **Cast by origin.** Gora is a foreigner, so an English voice speaking Hindi is right for him. Everybody else gets a voice that is native to the language.
5. **Then take the pauses out.** Acting engines breathe a lot. `take_voice.py` cuts every gap to 0.10 s, puts 0.035 s between speakers and speeds the whole take up by up to 20 %. 52 s of recording became 40 s.
6. **Change the voice as little as possible.** Pitch 0.8 and throat 0.95 made a young voice old enough for Dadi. A fake shake on top sounds unsettling: leave it out.

```bash
python3 scripts/take_voice.py <film dir> take.mp3 words.json
```

`words.json` comes from faster-whisper with word times. vidIQ and ElevenLabs offer dialogue engines that understand the brackets; they cost credits, so ask for the price first and say it. No cloned voices.

## Write lines people finish

Question or odd fact in the first second. Then a promise: "at the end there is one number". One idea per sentence, eight to twelve words. Repeat one short sentence three times and change who says it. End on the object from the first shot so the film loops.

## Sound

`k.cut(t, size)` is the sound of a cut (air, soft thump, wide tail) and `k.rise(t0, t1)` leads into a result; when to use which is in `edit-language.md`.

`scripts/soundkit.py` makes everything from code: nothing to license.

```python
from soundkit import Kit
k = Kit(film_dir)
k.fx(k.clink(2100), k.word('n1', 'chaabi'), .03)          # hang sounds on words
k.air(250, 1500, .010)                                     # room tone
k.bars(8, [(k.Dm, dict(tan=.7, tune=.7)), (k.A7, dict(pad=.9, tb=.5))], tune)
k.hole(k.line('d2') - .35, k.line('d2') + .75)             # silence before the joke
k.finish(loop=True)                                        # -14 LUFS, safe peaks
```

- **No bangs.** Hits are soft thuds (54-120 Hz with a 10 ms start), never above .20. `finish()` warns when a moment is more than 11 dB over the average.
- Sound tells what the picture cannot: weight, material, distance, what is behind the door.
- Count with pitch: each step one note higher. Remove with pitch: one note lower.
- Silence of 0.4-0.8 s is the strongest effect there is. Use it once or twice.
- `bars(n)` fits the film exactly and `loop=True` folds the echo into the start, so a loop has no seam.
- I cannot hear. Check numbers, then ask a person to listen once with headphones and once on a phone.
