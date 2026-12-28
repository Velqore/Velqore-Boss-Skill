---
name: velqore-boss-skill
description: All-in-one video and 3D asset skill. Decode any video into spatial prompts (camera, depth, light, motion, captions, sound), build original videos in code, turn pictures into 3D models, make assets for websites, games and Blender, and edit real footage with 15 built-in tools. Use whenever the user shares a video, reel, link or picture and says "make something like this", "decode this", "how was this made", "make this 3D", "animate this image", "make the edit better", or asks for a video script, hook, spatial prompt, prompt for an AI video model, animated short, explainer, Hinglish story, Gora Samjhayega geopolitics video, map video, cartoon with voices, captions, transitions, cutting or reframing, removing silences, shorts from a long video, motion graphics, HyperFrames, Remotion or three.js work, a 3D object, GLB model, game asset, low-poly or LOD version, sprite, small browser game, turntable, icon, or interactive 3D for a website, even if they do not name the skill.
---

# Velqore Boss Skill: decode, direct, build, edit

Four jobs, one language. **Decode** a sample into spatial prompts. **Direct** something new with them. **Build** it in code: film, 3D model, website or game asset, from words or from a picture. **Edit** real footage with the toolbox. No paid tools are needed.

The language is the *spatial prompt*: where everything stands, how far it is from the lens, where the light comes from, what it is made of, and when it moves. Most cheap-looking work fails on exactly those points, so settle them before drawing.

## Pick the route

| The user wants | Do | Read |
|---|---|---|
| "Decode this video", "how did they make this" | Route A | `references/decode.md` |
| A new video, with or without a sample | Route A if there is a sample, then B | `references/spatial-prompts.md`, `references/engine.md` |
| Prompts for an AI video or image tool | A or library, then `spatial.py prompt` | `references/spatial-prompts.md` |
| An object, icon, model, turntable, web element | Route C | `references/objects-web.md` |
| A picture turned into a model, an asset or a video | Route C, step 0 | `references/image-to-3d.md` |
| Assets for a game, a small browser game, a model for Blender | Route C with `--game` | `references/objects-web.md` |
| A script, a hook, dialogue, "make people stay until the end" | `scripts/script_style.py` | `references/script-style.md` |
| An advert, a product film, a car, anything fast | Route C for the product, then Route B | `references/adverts.md` |
| Captions, transitions, edit effects, "make the edit better" | `engine/type.js`, `engine/fx.js` | `references/edit-language.md` |
| Edit footage they filmed: cut, silence, captions, reframe, shorts from a long video, b-roll | Route D | `toolbox/README.md` |
| A video from HTML or React, slides, a moving chart, a fix for a three.js scene | Route D | `toolbox/README.md` |
| Voices that sound flat or robotic | `scripts/take_voice.py` | `references/voices-sound.md` |
| Voices or sound | speak.py, soundkit.py | `references/voices-sound.md` |
| Titles, hooks, length, publishing | | `references/shorts-playbook.md` |

Run `python3 scripts/setup_check.py` once. It says what is missing and how to get it.

## Route A: decode a sample

1. `python3 scripts/decode_video.py clip.mp4 study/ --depth "$DEPTH_ONNX"` and `python3 scripts/decode_audio.py clip.mp4 study/ --lang hi`. Run them side by side. Then `python3 scripts/decode_edit.py clip.mp4 study/`: the frames around every cut and what the sound does there.
2. **Look at every card** in `study/cards/`. The numbers find cuts, moves, focus and colour. Meaning, jokes and materials need eyes.
3. Crop close-ups of faces, cloth, hero object, floor, walls and outside views. Measure them with `scripts/decode_materials.py`.
4. `python3 scripts/spatial.py new study/measured.json study/spatial.json`, then fill in every shot. Lint it.
5. Write how it was made as *finding, evidence, how sure*. The makers' real prompts are not in the file, so call yours reconstructions.
6. End with three lists: **take**, **leave**, **beat**.

Finished examples: `samples/01-drawn-cards-in-real-rooms/` for rooms, light and materials, `samples/02` to `04` for captions, motion and transitions (`MOTION.md`). `samples/README.md` says which sample teaches what. Match their depth and save new studies next to them so the collection grows.

## Route B: make a new film

1. **Idea.** One sentence with an object, a person and a problem. Offer the best idea and one wildcard. Check `library/README.md` for shots that already did a similar job: reuse the geometry, change the subject.
2. **Script, in the Boss style.** This is the house style for every new video, whatever the topic: a false world that flips into a thing from the viewer's home, a worried asker against a proud expert, a secret promised early and paid at the end, one word to comment. Read `references/script-style.md`, run `python3 scripts/script_style.py new <film dir> "topic"`, fill the slots for this topic, and `check` until it says *in style*. Show the owner the hook and one wildcard. Use another style only when they ask for it. For true crime, accidents and war victims take the calm version described there.
3. **Voice.** `scripts/speak.py` for a first timing test: real timing changes the pictures. For the film that gets published, `script_style.py voice` gives the whole scene with feelings; record it as one acted take and cut it with `scripts/take_voice.py`.
4. **Spatial file.** Every shot in the format. `lint`, then `board`, and look at the board. When a sample was decoded, name the 3-5 principles you take and where you use each.
5. **Look test.** Build the room, light and cast. Draw one still per shot with `run.js still` at scale .4. Fix until every still could be a poster. This step decides the quality.
6. **Edit.** Choose the accent words, at most three kinds of transition and the one moment that breaks the pattern (`references/edit-language.md`). Draw the frames around every cut and look at them in one sheet.
7. **Sound** with `soundkit.py`, hung on words and cuts.
8. **Render** with `scripts/make.sh`, in the background when it takes more than a few minutes.
9. **Check** with `scripts/qa.py` and look at its sheet. Watch the first second and the loop.
10. Hand over the film, what was taken from the sample, facts with sources, and what you could not verify (you cannot hear the sound).

Start from `examples/chaabi/` (paper people, room, story), `examples/dadi-ka-sawaal-1/` (Gora, map, moving type, every edit effect), `examples/gora-map/` (host and map), `examples/glass-test/` (hero object), `examples/from-image/` (a picture becomes a prop), `examples/boss-one-nyc/` (advert, speed, New York) or `examples/promo/` (motion graphics, product promo, 28 s).

## Route C: make a 3D object, web asset or game asset

0. **From a picture?** Look at it, then choose the way in `references/image-to-3d.md`: `scripts/from_image.py` for turned, flat and front-facing things, by hand for hero objects, figures and anything seen at an angle. Say that the back is invented. Continue at step 3.
1. Describe it like its maker: shape, process, size in metres, two or three materials, one sign of use.
2. Write `studio/objects/<name>.js`. Look at a still. Fix proportion before surface.
3. `node studio/export.js studio/objects/<name>.js out/<name> --rig studio|gold|night`. Add `--game` for light copies, a collision shape and 8-way sprites.
4. Look at `hero.png`, at `icon-64.png`, and open `embed/index.html`. Check the weight in `manifest.json`.
5. The same module can star in a film. A film that starts from the owner's picture shows the change: flat, lifted, turning, in the story (`examples/from-image/`).

## Route D: use the toolbox

Fifteen outside skills and tools sit behind one door. Ours draws new worlds; these work on real footage, HTML, React and general three.js.

1. `python3 toolbox/toolbox.py find "what the user wants"` names the right one and the file to read. Read only that file.
2. `install first`? Say what will be fetched and from where, then `python3 toolbox/toolbox.py install <name>`.
3. Work on a copy, never on the user's only file.
4. Before any HyperFrames command: `export HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1`.
5. Finish like our own films: captions by `references/edit-language.md`, `scripts/qa.py` at the end.

If an outside skill disagrees with the boundaries below, the boundaries win.

## What makes it look expensive

- **One hard light with a pattern.** Lit parts about eight times brighter than shaded ones.
- **Something soft and close to the lens** in at least half of the shots.
- **The light or the focus acts** while the camera rests.
- **One colour that only the story object has.**
- **Different clocks:** puppets 12 times a second, camera and light 30.
- **Wear:** stains, bevels, repaired seams, missing teeth.
- **Restraint:** one big idea per shot, silence before the joke.

## Boundaries, and why

- Learn from samples, do not clone them. Change cast, story, setting, jokes and music. Copies get removed, and they lose against the original anyway.
- Do not clone a voice or put a real person into a scene, a pose or a sentence that did not happen.
- Any India map is complete, uncovered and credited. `guardIndia()` enforces it.
- Sounds stay soft. People watch with headphones.
- Only state facts that good sources agree on. Label illustrations.
- Never promise views. Never publish, schedule, delete or re-upload without a clear yes for that exact post.
- Keep keys, e-mail addresses and private photos out of project files and out of this repository.

## Folder map

```
scripts/     decode_video, decode_audio, decode_edit, decode_materials, record_spatial, spatial, script_style, from_image, speak, take_voice, soundkit, make, qa, setup_check
engine/      kit, cine (light, fog, lens), cutout (paper people), glass, map, subs (captions), type (moving type), fx (edit effects), speed (motion blur), actors/gora, run
studio/      object studio, exporter, objects/ (boss-car, brass-key, ...), sets/ (kitchen, indian-room, new-york), cast/
library/     our best shots as spatial prompts, recorded cameras, measured films
samples/     decoded videos
voices/      cast.json
references/  read the one you need, when you need it
examples/    films that render as they are
toolbox/     15 outside skills: toolbox.py, catalog.json, README.md
```

When something new works, or fails, add it: a shot to `library/hero-shots.json`, a mistake to `references/pitfalls.md`, a voice to `voices/cast.json`. The skill should be better after every film.
