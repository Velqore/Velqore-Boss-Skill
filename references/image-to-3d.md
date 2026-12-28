# From a picture to a 3D model, and into a film, a page or a game

One picture is enough for a model. `examples/from-image/` shows the whole way: a flat picture, the model, the model in a film.

```bash
python3 scripts/from_image.py photo.jpg out/pot --height 0.24 --finish matt --name "Clay pot"
node studio/export.js out/pot/clay-pot.js out/pot/export --game
```

## 1. Look at the picture first

You can see it, the script cannot. Decide the way by what is in it:

| In the picture | Way | What you get |
|---|---|---|
| Bottle, cup, vase, lamp, fruit, **seen from the side** | `--kind turned` | a full body, good from every side |
| Logo, key, tool, coin, badge, tile, sticker | `--kind plate` | cut out with its holes, real thickness, good from every side |
| A thing with a front that matters: toy, shoe, mask, building front | `--kind relief` | a rounded body, good for about 50 degrees to each side |
| Seen from above or at an angle, arms and legs, thin parts, glass | **by hand** | write `studio/objects/<name>.js` from what you see. The best quality. `study.json` gives outline and colours |
| A person or a pet | **by hand, stylised** | a paper or cartoon figure in our style (`engine/cutout.js`). Ask whose picture it is. No fake photo of a real person |
| A place, a room, a landscape | layers | cut near, middle and far apart (`cutout.png`, `depth.png`), set them at real distances, move the camera a little |
| A sketch or a drawing | plate, or by hand | the drawing becomes the outline |

Several pictures of the same thing (front, side, back) make the by-hand way much better: read the proportions off each side.

**Hero object of a film or a brand? Build it by hand,** with the picture beside it. The automatic ways are for props, first drafts and flat things.

## 2. Say what is invented

A picture shows one side. The back, the inside and the underside are a guess, always. Tell the owner, and ask for a second picture if the back will be seen.

Light in the photo stays in the skin of the model: a bright spot will not move when the lamp does. Ask for a picture in soft, even light, or build by hand with our own materials.

## 3. Check

1. `cutout.png`: is the whole thing there, and nothing else? If not, give `--box`, set `CUTOUT_ONNX`, or ask for a PNG without background.
2. The turntable: look at 90 and 180 degrees, not only at the front.
3. `--height` is the real height in metres. It decides whether the thing fits next to our other props.

## 4. Into a film

```js
import { build as pot } from '/film/model/clay-pot.js';      // copy the module into the film folder
const p = pot(K, { parent: room }); p.position.set(0, TOP, .3);
```

The best hook is the change itself: the flat picture first, then it lifts off the paper, gets thick, turns, and lands in the story. That is what `examples/from-image/film.js` does in seven seconds.

## Rights

Use pictures the owner made, bought or may use. Do not rebuild protected characters or other brands' products and logos for a project that is not theirs. Private photos stay out of the repository.
