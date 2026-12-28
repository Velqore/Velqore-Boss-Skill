<h1 align="center">Velqore Boss Skill</h1>
<p align="center"><b>The all-in-one video and 3D asset skill for Claude</b><br>
Send a video, a picture or one sentence. Get a finished film, a 3D model, a website asset or a game asset, all made in code.</p>
<p align="center"><a href="#install">Install</a> · <a href="#what-it-makes">What it makes</a> · <a href="#say-it-in-your-own-words">What to say</a> · <a href="#one-picture-to-3d">Picture to 3D</a> · <a href="#games-websites-and-3d-modelling">Games, websites, 3D</a> · <a href="#what-is-inside">Inside</a></p>

<a href="examples/boss-one-nyc/boss-one-nyc.mp4"><img src="assets/boss-one-banner.gif" alt="A racing car bursts into New York, the driver says What traffic, the car crosses Brooklyn Bridge, and a grandmother stops it" width="100%"></a>

<p align="center"><b>BOSS ONE</b>: one picture of a car became this 31 second advert. The car, New York, the voices and the engine sound are all made by this skill.<br><a href="examples/boss-one-nyc/boss-one-nyc.mp4"><b>Watch with sound</b></a> · <a href="examples/boss-one-nyc/film.js">source</a> · <a href="references/adverts.md">how it was made</a> · <a href="examples/boss-car/">the car as a 3D file</a></p>

<table>
<tr>
<td width="33%"><a href="examples/from-image/from-image.mp4"><img src="examples/from-image/preview.gif" alt="A flat picture of a key becomes a 3D key and lands in a film" width="100%"></a></td>
<td width="33%"><a href="examples/mini-game/index.html"><img src="examples/mini-game/preview.gif" alt="A small game: catch falling keys with a glass of chai" width="100%"></a></td>
<td width="33%"><a href="examples/promo/promo.mp4"><img src="examples/promo/preview.gif" alt="The promo film of this repository" width="100%"></a></td>
</tr>
<tr>
<td><b>Picture to 3D to film</b><br>One picture in, a model out. <a href="examples/from-image/film.js">Source</a></td>
<td><b>Browser game</b><br>Made with our own models. <a href="examples/mini-game/index.html">Source</a></td>
<td><b>Motion graphics ad</b><br>28 s, the repo's own promo. <a href="examples/promo/film.js">Source</a></td>
</tr>
</table>

No camera, no video editor and no paid tools were used for the pictures on this page. Every frame is drawn by the code in this repository.

## What it makes

| You bring | You get |
|---|---|
| **A video you admire** | its recipe: camera, depth, light, materials, motion, captions, cuts and sound, written as *spatial prompts* you can reuse |
| **An idea or a topic** | hook, script, characters, voices, sound, captions and the rendered film, vertical or wide |
| **A picture** | a 3D model, and a video in which the picture becomes the model |
| **A product or an object** | GLB model, transparent pictures, icons, turntable, hover animation, drag-to-turn web page |
| **A game idea** | game-ready models with light copies and a collision shape, 2D sprites, or a small browser game |
| **Your own footage** | cuts, captions, silence removal, vertical reframing and shorts, with 15 built-in tools |

## Install

You need [Claude Code](https://claude.com/claude-code), `ffmpeg`, Node 20 or newer and Python 3.

```bash
git clone https://github.com/Velqore/Veqlore-Boss-Skill ~/.claude/skills/velqore-boss-skill
```

```bash
pip install numpy scipy soundfile opencv-python-headless edge-tts praat-parselmouth faster-whisper onnxruntime
```

```bash
cd ~/.claude/skills/velqore-boss-skill/engine && npm install && cd .. && python3 scripts/setup_check.py
```

The last command tells you what is missing and how to get it. Inside Claude the skill is called `velqore-boss-skill`, because skill names must be lower case.

## Say it in your own words

| For | Say something like |
|---|---|
| Video | "Sona mehenga kyun hai, is par ek video banao" |
| Decoding | "Decode this reel and make one for my channel in the same quality, new story" |
| AI video tools | "Give me the spatial prompts of this clip" |
| Advert | "Is car ki photo se ek racing ad banao, New York mein" |
| Picture to 3D | "Is photo ka 3D model banao, phir ek 10 second ka ad" |
| Website | "Make a brass lamp for my landing page: model, transparent picture, icon, hover spin" |
| Game | "Make a treasure chest for my Godot game, with a light version for far away" |
| Editing | "Is podcast se 5 shorts nikaalo" or "remove the silences and make it vertical" |

## One picture to 3D

```bash
python3 scripts/from_image.py photo.jpg out/key --height 0.09 --finish metal
```

| The picture shows | How it is built | Result |
|---|---|---|
| a bottle, cup, vase or fruit from the side | the outline is spun round | full body |
| a logo, key, tool or badge | cut out with its holes and given thickness | full body |
| something with a clear front | the front follows the depth of the photo | good to about 50 degrees each side |
| a car, a figure, a hero product | Claude models it by hand from what it sees | best quality |

Straight talk: one picture never shows the back, so the back is a guess. More pictures give a better model. [Full guide](references/image-to-3d.md)

## Games, websites and 3D modelling

One command turns an object into everything:

```bash
node studio/export.js studio/objects/brass-key.js out/key --rig gold --game
```

- **Games:** three levels of detail (31,688, 11,090 and 2,534 triangles for the brass key), one mesh per material, real metres, pivot on the ground, collision shape, eight-direction sprites. Loaded in Godot 4.3.
- **Websites:** GLB, WebP and PNG with transparent background, icons down to 64 px, share image, hover sprite and a page that loads 3D only when it is on screen.
- **3D modelling:** opens in Blender 5.3 at the right size, with every part and material still separate.
- **Ready to try:** [the racing car of the advert](examples/boss-car/) as game files, 5.2 m long, 88,882, 31,110 and 7,109 triangles.
- **Not included:** skeletons and walk cycles. Unity and Unreal are not tested yet.

## What is inside

| Folder | What |
|---|---|
| `SKILL.md` | the four routes: decode, direct, build, edit |
| `scripts/` | decoders, picture to 3D, script writer, spatial prompt tool, voices, sound, checks |
| `engine/` | draws films frame by frame: light beams, lens blur, paper people, glass, maps, moving type, speed blur, edit effects |
| `studio/` | object lighting and the exporter for web, games and films |
| `library/` | 31 of our best shots as spatial prompts, real cameras of 9 films, measurements of 9, scripts in the house style |
| `samples/` | studies of 11 videos, each with its lessons (the clips themselves are not included): [what each one teaches](samples/README.md) |
| `toolbox/` | 15 outside skills and tools: FFmpeg, Ghost Editor, HyperFrames, three.js and more, with their licences: [the list](toolbox/README.md) |
| `references/` | guides Claude reads when needed |
| `examples/` | films, objects and a game that rebuild from source |

## Good to know

- Voices are synthetic. The skill does not clone real people's voices and does not put real people into scenes that never happened.
- It learns from samples and then makes something new. It does not copy them.
- Nobody can promise views, and this skill does not either.
- Licences and sources: [CREDITS.md](CREDITS.md)

## How it writes

Every new video starts in the Boss style: the first second shows something that is not true ("Yeh samundar nahi hai..."), then it turns out to be a thing from your own home ("...yeh Dadi ki chai hai!"). A worried asker, a proud expert, a secret at the end. The whole recipe: [`references/script-style.md`](references/script-style.md).

## Licence

- **Code, prompts and guides:** MIT, see [`LICENSE`](LICENSE).
- **Toolbox:** each folder keeps the licence of its makers.
- **India outline:** DataMeet, CC BY 4.0. Credit it in every film that shows the map.
- **Not part of the licence:** the names Velqore and Gora Samjhayega, and the finished films in `examples/`. Make your own cast and channel.

Voices are AI. Everything else you need to credit is in [`CREDITS.md`](CREDITS.md).
