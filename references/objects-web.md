# Objects for websites, games, 3D programs and films

One object module gives you every format: a model for the web, transparent pictures, icons, a share image, a turntable, a hover sprite and an interactive page.

```bash
node studio/export.js studio/objects/brass-key.js out/key --rig gold --unit 10
node studio/export.js studio/objects/cutting-chai.js out/chai --bg "#1d2a24"
```

| File | For | Notes |
|---|---|---|
| `model.glb` | web 3D, games, AR viewers | aim under 60 000 triangles and 1.5 MB; procedural stains become plain colour and roughness here |
| `hero.png`, `hero.webp` | page header, product shot | 2048 px, see-through background |
| `icon-512/192/64.png` | app icon, favicon, stickers | check the 64 px one: if you cannot read it, simplify the object |
| `og.jpg` | link preview, 1200x630 | the object sits on the right, the left 60 % is free for your title |
| `turntable.webm` | see-through video over any page | works in Chrome, Edge and Firefox; Safari needs the MP4 or the sprite |
| `turntable.mp4` | reels, slides | on the colour given with `--bg` |
| `sprite.webp`, `sprite.css` | spins on hover without 3D | respects "reduce motion" |
| `embed/` | drag-to-turn page | loads 3D only when visible, shows a picture first. Copy `.object3d` and the script into any page |

## For games: add `--game`

```bash
node studio/export.js studio/objects/brass-key.js out/key --rig gold --game
```

| In `game/` | For |
|---|---|
| `lod0.glb`, `lod1.glb`, `lod2.glb` | near, middle and far. About 100, 35 and 8 % of the triangles, one mesh per material |
| `collider.glb` | a simple closed shape, 64 triangles or fewer. Named `-colonly`, so Godot turns it into a static body by itself. A key ring becomes solid: build colliders with holes from boxes |
| `sprites8.png`, `sprites8.json` | eight directions for 2D games |
| `game.json` | size, triangles, draw calls, weight |

Real metres, y up, pivot in the middle of the base: put it at floor height and it stands. Do not use `--unit` for games.

Tested: the files pass the official glTF checker without errors, load in Godot 4.3 and in Blender 5.3 at the right size, and run in a browser game (`examples/mini-game/`). Unity and Unreal read glTF through their own importers; we have not tried them, so say that.

What this does not make: skeletons, walk cycles, or levels. Models are still things. Move them with code, or rig them in Blender.

**A whole small game:** start from `examples/mini-game/index.html`: loading, light copies by distance, touch, mouse and keys, score, lives, start and end card. Test it with fixed time steps (`game.step(1 / 60)`), not by waiting.

## For Blender and other 3D programs

`model.glb` opens with File, Import, glTF. Parts keep their own mesh and material, so everything stays editable. Our worn, spotty surfaces are drawn by code and arrive as plain colour and roughness; paint or bake them there if the model needs them. For 3D printing the parts must be joined into one closed body first.

`--rig` is the lighting: `studio` (neutral), `gold` (warm metal), `night` (blue and orange rims). `--unit 10` makes a 9 cm key 0.9 units tall, which most viewers like.

## Write a new object

```js
export const meta = { name: 'Steel lunch box', elevation: 18, azimuth: 30 };
export function build(K, o = {}) {
  const g = K.group(0, 0, 0, o.parent || K.scene);          // real size in metres
  const steel = K.mat('steel', 0xd6dade, .22, 1);
  // the outline goes up the outside, over the rim and down the inside, or the bowl has no inner wall
  K.lathe([[0, 0], [.066, 0], [.0705, .004], [.072, .046], [.0745, .048], [.0745, .050], [.0715, .0505], [.0700, .047], [.0685, .006], [0, .005]], steel, 0, 0, 0, g);
  for (const s of [-1, 1]) K.torus(.013, .0022, steel, s * .0708, .034, 0, g, { arc: Math.PI, r: [Math.PI / 2, 0, -s * Math.PI / 2] });   // handles
  return g;
}
```

1. **Describe it as a maker would:** turned, cast, folded, stitched, carved? `lathe` for turned things, `extrude` with a small bevel for plates, `torus` for rings, `box` and `cyl` for the rest.
2. **Real size.** Look it up. Wrong proportions are the first thing people feel.
3. **No perfect edges.** Bevel 1-3 % of the size. A bevel catches the light line that says "solid".
4. **Two or three materials, one of them worn.**
5. **One detail that tells a story:** the missing tooth of the key, foam bubbles in the tea, a name scratched into the lid.
6. Small repeated parts need few segments: `IcosahedronGeometry(r, 2)` instead of `ball()`.

The same module works in a film: `import { build } from '/studio/objects/brass-key.js'`, then move the group.

## Prompts for web assets made with an image model

> **Object icon.** [OBJECT] seen from 30 degrees above, three-quarter view, centred, filling 80 % of the square. Made of [MATERIAL] with [ONE SIGN OF USE]. One large soft light from the upper left, one thin warm rim from behind right. Soft contact shadow only. Plain flat [COLOUR] background, no text, no border.

> **Hero scene.** Wide 16:9. [OBJECT] stands in the right third on [SURFACE]; the left 55 % is calm and one tone darker, free for a headline. Low side light through [PATTERN], long shadow pointing to the empty side. 70 mm lens, soft background, no text.

> **Icon family.** Six objects: [LIST]. Same camera, same light, same material rule ([RULE]), same optical size. Grid of three by two on one flat colour, equal gaps, no text.

> **Seamless texture.** Straight-down view of [MATERIAL], even light without shadows, no object, no edge that stands out, details about [SIZE] each, tiles without a visible seam.

## On the page

- One moving 3D object per screen. Two compete and both lose.
- The object should do something the text says: the key turns when the reader reaches "unlock".
- Give the empty side of the picture to the headline. Text over a busy object fails contrast rules.
- Always: a poster picture, `alt` text, keyboard focus if it can be used, and stillness for people who ask for reduced motion.
- Weight budget for the first screen: under 1.5 MB in total, 3D loaded after the text.
