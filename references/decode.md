# Decode a sample video

Goal: understand the clip so well that you can make something **new** in the same class. Measure first, look second, write third.

## 1. Measure

```bash
python3 scripts/decode_video.py  clip.mp4 study/ --depth "$DEPTH_ONNX"     # about 10-45 s for a one-minute clip
python3 scripts/decode_audio.py  clip.mp4 study/ --lang hi                 # words, voices, tempo, hits, silences
python3 scripts/spatial.py new   study/measured.json study/spatial.json    # empty spatial prompts with the numbers filled in
```

`--depth` is optional. `--lang` takes hi, en and so on; leave it out to detect. Behind a strict network set `HF_HUB_DISABLE_XET=1` before the first run.

Then the edit itself: `python3 scripts/decode_edit.py clip.mp4 study/ [more times]`. It lays out 12 frames around every cut and measures bass, highs and stereo width at that moment. Add the times where big words appear.

**Known limit:** in clips that are mostly black (stage, night, text on black) real cuts can be missed, because little changes in the whole picture. Step through such clips at 3 frames a second and add the cuts by hand. The same goes for clips that melt from scene to scene: sample 14 has about 29 scenes, the finder reported 8.

## 2. Look

Open **every** card in `study/cards/`. Each shows start, middle and end of a shot with a 0-1 grid, the depth map (red is near) and the numbers. The numbers cannot see jokes, meaning or materials. You can. For each shot note:

- the job of the shot and what changes between the three frames
- who or what stands near, middle and far, with boxes read off the grid
- where the light comes from, what pattern it makes, and whether it moves
- what the camera does. Trust the number when `trust` is above 0.6. Below that, a big moving subject probably fooled it: judge by eye
- focus pulls: `rack_focus` only reports the strong ones, slow or partial ones need your eyes
- the seam to the next shot

Tested on a film whose cuts we know: all 7 real cuts found within one frame, plus one false cut on a sudden dark flash. Check very short shots.

A shot longer than 6 s is often a hidden sequence. Cut strips from it:
`ffmpeg -ss 23 -t 11 -i clip.mp4 -vf "fps=2,scale=180:-2,tile=11x2" -frames:v 1 strip.jpg`

## 3. Materials, objects, assets

Crop close-ups of everything that makes the picture rich: faces, hair, cloth, the hero object, floor, wall, the set from outside. Then measure them:

```bash
python3 scripts/decode_materials.py clip.mp4 patches.json study/
```

`patches.json` is a list of `{"name", "t", "box"}`. Keep **one material per box** and keep letters out: white print fools the gloss number, a contour line raises the contrast. For every object answer: What shape is it built from? What is the surface? How does it react to light? What is worn, chipped, repaired? How is it drawn or modelled? Where is it reused?

## 4. How was it made?

Write a small table: finding, evidence, how sure. Useful tests:

| Question | Test |
|---|---|
| Real 3D set or separate pictures? | do the same props keep their places from different angles, with correct perspective |
| Drawn or modelled figures? | does a head pass through the angles between front and side, or does it swap |
| One texture or redrawn each time? | match a print between two shots point for point |
| Light in the scene or painted on? | does a shadow edge run from the wall over the body without a break |
| AI video? | textures that swim, letters that change, fingers and small props that differ between shots |

A finished video never contains the makers' prompts or project files. Say so. What you write are **reconstruction prompts** that aim for the same quality.

## 5. Voices

`audio.json` gives pitch, range, pace and level for every line. Describe the performance and cast it to a preset in `voices/cast.json`. Do not clone the voice of a person who has not agreed, and do not publish another creator's lines.

## 6. Write it up

Copy the shape of `samples/01-drawn-cards-in-real-rooms/`: `README.md` (rhythm, why it works, how it was made), `spatial.json`, `ASSETS.md`, `VOICES.md`, cards. Finish with three lists: **take** (principles), **leave** (their characters, story, jokes, logo, music), **beat** (what we will do better).

## 7. Use it in the next film

1. Pick 3-5 principles, not twenty.
2. Pick one idea from our own `library/` that this clip does not have.
3. Change at least the cast, the material, the setting and the story. If someone who knows the sample would call it a copy, change more.
4. Write `spatial.json` for the new film, run `lint` and `board`, then build.
5. Put a still next to the sample's card. Ask what still looks cheaper: usually light ratio, foreground, or stiffness.
