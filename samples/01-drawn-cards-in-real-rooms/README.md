# Sample 01: drawn cards in real rooms

The sample is an 80-second Hinglish comedy by **@SIFU.STUDIO** (the copy we have was posted by **lafda_Inc**). It is here for study. The clip, its characters, jokes and logo belong to its makers: learn the craft, make your own cast and story. The clip itself and pictures from it are not included here.

| File | What it holds |
|---|---|
| `spatial.json` | all 30 shots as spatial prompts: camera, layers with positions and distances, light, action, sound |
| `PROMPTS.md` | the same 30 shots as ready text prompts for a video model |
| `ASSETS.md` | how characters, props, sets and surfaces are designed and built, with a prompt for each |
| `VOICES.md`, `voices.json` | who speaks, how, and which free voice to cast |
| `measured.json` | numbers from the decoder |
| `materials.json`, `patches.json` | 19 surfaces measured |
| `board.jpg` | blocked-out storyboard |

## The rhythm

30 shots in 80 s. Average 2.7 s, median 2.4 s, shortest 0.4 s, longest 11.4 s (one take through three rooms). First cut at 1.5 s. 43 % of the shots have a locked camera: the light or the focus moves instead. Three shots pull focus (9, 12, 14). -14.1 LUFS, music around 91 BPM (weak pulse), speech in 76 % of the time, and nine short silences that sit in front of the jokes. Captions: rounded bold white with a black edge, two or three words, always at 76-79 % of the height.

## Why it looks expensive

1. **Flat characters, real light.** The people are drawings. The room is three-dimensional. Sun, blind shadows, fog and lens blur treat both the same. That one decision does most of the work.
2. **The light acts.** In shot 5 the camera is dead still for 2.7 s while a patch of sun slides from him to her. It turns a line of narration into a love scene.
3. **One cold colour.** Every frame is warm or green. Only the water glass is electric blue, so the eye always finds the story object.
4. **Something is always near the lens.** Table edge, curtain, cap, cot, gloved hand. 16 of 30 shots have a soft foreground.
5. **Focus tells the joke.** Glass, then eyes. Baby, then the four staring relatives.
6. **Stillness is timed.** In shot 14 half the frames are frozen; the pause is the punchline.
7. **The set is reused, the meaning changes.** The corridor introduces him, titles him, tires him, and later lets the grandmother out.
8. **The object carries the plot.** The glass flies, waits, fills, is begged for, is labelled by the crew, and closes the film.

## How it was probably made

The makers have not published their method anywhere we could find, and a finished video does not contain its prompts or project files. This is what the picture itself shows.

| Finding | Evidence | Sure? |
|---|---|---|
| The rooms are one persistent 3D set | the same gas cylinder, paper stack, coat hooks and hanging black umbrella keep their places in shots 6, 7, 8, 10 and 24, seen from different distances with correct perspective | high |
| The characters are flat drawings standing in that set | heads swap between drawn front, three-quarter and back views and never turn through the angles between; contours keep an even weight | high |
| They receive the room's light | shadow edges run from the wall across the bodies without a break (shots 1, 5, 10) | high |
| Clothes are painted once and reused | the shirt print matches itself point for point between shots (37 matching points at 14.0 s, 20 at 49.0 s, 13 at 33.4 s) | medium to high |
| The picture in the water is a designed effect | it is upside down; a straight glass of water swaps left and right, not top and bottom | medium |
| The town keeps its geometry while seasons change | every building stays on its pixel through summer, night, autumn and snow | high |
| The software | could be Blender, or After Effects with rendered sets, with or without AI-made textures | unknown |

## What we rebuilt from it

`examples/chaabi/` is a 16-second film in the same class of picture with our own cast: jointed kraft-paper puppets with torn edges, brass pins and block-printed cloth. `examples/glass-test/` rebuilds the glass.
