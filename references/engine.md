# The engine

A film is a folder: `film.json` (size), `film.js` (what is drawn at time t), and optionally `script.json`, `sound.py`. A headless browser draws every frame exactly, ffmpeg joins them. Nothing depends on the previous frame, so parts can be redrawn alone and several workers share the job.

```js
// film.js
import { puppet, card } from '/engine/cutout.js';
export function build(K) {                       // called once: make the world
  const { box, ball, mat, look, sunAt, focusOn, onTwos, env, LK, GD } = K; env(0x9fb6c8, 0x3a2414, [[-5, 4, 2, 4, 6, 0xffe2b0, 5]], .6);
  box(4, .1, 6, mat('floor', 0x8a6a48), 0, -.05, 0); box(4, 3, .1, mat('wall', 0xb9a27a), 0, 1.5, -1.6); box(.7, .7, .7, mat('wood', 0x5a3419), 0, .35, 0);
  const hero = ball(.24, mat('brass', 0xb9852f, .3, 1), 0, .94, 0);
  return t => {                                   // called for every frame: set everything from t
    hero.position.y = .94 + .10 * Math.abs(Math.sin(onTwos(t) * 5)); look([0, 1.2, 2.6], [0, .95, 0], 38); sunAt([-1, .45, .7], [0, .8, 0], 2.2, 6, 7, 0xffdca8); focusOn([0, .94, 0], 12);
    return x => {};                               // optional 2D drawing on top, x is a canvas context
  };
}
```

**Golden rule: only `t` may decide what a frame looks like.** No random numbers (use `hash(n)`), no clocks, no counters that add up, no objects shared between frames that somebody changes.

## Commands

```bash
cd engine && npm install                                             # once
node run.js still ../examples/chaabi /tmp/look .4 1.6 3.0 7.5         # scale .4, any times; look before you render
scripts/make.sh examples/chaabi out/chaabi.mp4 3                      # voice, sound, picture, join, check
```

About 1.5-2 frames a second at 1080x1920 with 3-4 workers on 4 cores and no graphics card. Stop and start again whenever you like: finished parts stay in `<out>.picture.mp4.parts`. After changing a shot, delete only the parts it touches (45 frames each).

## kit.js

| Call | Does |
|---|---|
| `look(pos, target, fov, {hand, roll})` | camera; `hand` 0 tripod, .3 breathing, 1 held |
| `focusOn(point, blur, max)`, `rack(a, b, k, blur)` | lens blur in pixels for things far behind; `rack` pulls focus from a to b |
| `sunAt(direction, centre, half, distance, power, colour)` | sun with soft shadows and visible beams; keep `half` as small as the scene allows |
| `lite(key or rim, pos, target, power, colour)`, `fill`, `hemi` | extra lights |
| `env(sky, ground, panels, k)` | what shiny things reflect |
| `LK.den`, `LK.moonC`, `LK.aoR`, `LK.aoK` | air density, beam colour, contact shadow size and strength |
| `GD.ex`, `.con`, `.sat`, `.vig`, `.bloom`, `.shT`, `.hiT` | exposure, contrast, saturation, dark corners, glow, tint of shadows and highlights |
| `box cyl ball torus lathe extrude add group` | shapes, metres |
| `ctex(w, h, draw)` | picture painted on a canvas as a texture |
| `onTwos(t)` | time in steps of 1/12 s for puppets |
| `seg smooth back out lerp clamp hash` | timing helpers; `seg(t, a, b)` runs 0-1 between two times |
| `screen(x, y, z)`, `guard(points, boxes)` | where a point lands in the picture; stop the film if a label covers a face |

## Other files

- `cutout.js`: `puppet(spec)` with `.pose({look, lid, brow, smile, m, head, L:[shoulder, elbow], R, legs, lean})`; `card()`, `blockPrint()`, `MOTIF`, `drawFace()`, `pin()`.
- `glass.js`: `waterGlass()`, `stream()`.
- `map.js`: `country(name)`, `project([lon, lat])`, `guardIndia(group, overlayBoxes)`, `names`, `credit`. One unit is 1000 km, equal area, so sizes compare honestly.
- `subs.js`: captions `reels` (big caps, the spoken word turns yellow), `soft` (rounded white, quiet), `paper` (ink on a torn strip); `chip`, `foot`, `text`, `popIn`. Pick with `LK.captions = {style: 'soft', y: .775}`, or `false`.
- `actors/gora.js`: `act(pose, position, turn, scale)`, `ARM.talk/open/point/up/hip/chin/hug`, `poseAt(t, keys)`, `face()`.
- `studio/sets/indian-room.js`: `room(K)` builds the room in named groups (floor, ceiling, left, right, back, cabinet ...), so it can be taken apart. `studio/cast/paper-family.js`: `family(K)` returns dadi, boy and man.
- Timing by words: `wordAt('n1', 'chaabi')`, `lineAt('n1')`, `lineEnd('n1')`, `MOUTH('dadi')`. Hang every event on a word, never on a number you typed.

## Edit effects and moving type

| File | Does |
|---|---|
| `type.js` | captions in three voices that belong to the shot: `script`, `phrase`, `draw`, `leaveWith`, `bigWord` (a giant word standing behind the actor), `fromMouth` |
| `speed.js` | speed blur that keeps the hero sharp: `LK.speed = shutter(cam, before, objectNow, objectBefore, half)`; see `adverts.md` |
| `fx.js` | what happens to the finished frame around a cut: `whipOut/In`, `zoomBlur`, `focusOut/In`, `flash`, `punch`, `windowTo`, `bars`, `ring`, `shake`, `dim`. Hang them in `LK.post = (x, cv) => {...}` |

How and when to use them: `edit-language.md`. Working example: `examples/dadi-ka-sawaal-1/film.js`, look for `const edit`.

`map.js` has a flat world as well: centre `[lon, lat, 'flat']`, and `sheet(list, {...})` for many countries in one mesh.

## Order of work that saves hours

1. Voice first, so timing is real. 2. Whole room with one light. 3. One still per shot at scale .4. 4. Fix light and framing until the stills could be posters. 5. Movement: look at five stills inside each shot. 6. Render. 7. `qa.py` and look at the sheet.

## Drawn 2D films: `engine/ink.js`

Set `"flat": true` in `film.json`. Then there is no 3D at all: `film.js` exports `build(I) => t => c => { ... }` and draws on a canvas of 1080 x 1920 units. Ten pictures a second at full size, about five times faster than the 3D stage.

| Tool | What it does |
|---|---|
| `shape`, `line`, `ink`, `union` | fill and a dark blue line that breathes; `union` joins limbs so that no joint shows |
| `tube`, `ik` | arms, legs, trunks, ribbons |
| `figure(c, draw, {rims, tint, smear, bw, blur, a})` | one figure on its own sheet: rim light, night tint, motion smear, pure black and white |
| `brush`, `scratch`, `paint(name, w, h, f)` | painted backgrounds, drawn once and kept |
| `puffs(c, bank(...), [light, mid, dark])` | picture-book clouds, snow, dust, the cloud that hides a fight |
| `bolt`, `rain`, `cracks`, `glow`, `ticks` | lightning, rain, cracks, light, fur |
| `tw(t)` | time on twos, for quiet acting. Action uses plain `t` |

Cast in `studio/cast/storm-gods.js`: Thor, Indra, elephant, goat, two children, hammer, thunderbolt. Poses are plain points; `mixPose(a, b, k)` moves between them. Finished film: `examples/rain-pact/`.
