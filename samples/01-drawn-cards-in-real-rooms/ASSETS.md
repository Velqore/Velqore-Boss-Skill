# Assets of sample 01: design, build, prompt

Each block says what the asset looks like, how to build it in our engine, and a prompt for an image or video model. Put your own subject in [BRACKETS]; do not ask a model for the original characters or the studio's name.

## The master style prompt (put it in front of every other prompt)

> Mixed-media animation still. Flat hand-inked paper-card characters stand inside a fully three-dimensional, physically lit miniature Indian home. The characters are 2D drawings with a thick, slightly uneven black contour and a hairline white keyline just inside it, filled with real scanned fabric. The room has real materials: stained plaster, waxed terrazzo, old wood, corduroy. One hard low sun enters through a window and throws blind or grille shadows continuously over wall, furniture and characters. Dust floats in the beams. Shallow depth of field with a soft foreground object close to the lens. Soft bloom on the window, light film grain, warm blacks. Vertical 9:16.

**Leave out:** outlines on the set, evenly lit characters, sticker drop shadows, 3D-rendered plastic skin, glossy faces, purple-orange gradients, letters or logos in the picture.

**The five words that matter most:** *flat card*, *lit by the room*, *one hard sun*, *soft foreground*, *one cold prop*. Drop any one and the look falls apart.

## Characters

| Part | Design rule | Measured |
|---|---|---|
| Head | almost a circle, as wide as the shoulders or wider, about a third of the height | - |
| Contour | black, thicker under the chin and at the sides, thin near the hair | 3 % of the body width |
| Keyline | thin off-white line between contour and cloth, like a cut sticker | about 0.5 %, by eye |
| Eyes | ring, white, small pupil with one or two highlights, heavy upper lid line; the lid height is the mood | - |
| Skin | paper white, matte; soft grey stubble dots, hatched blush, pencil wrinkles | lit #fcf5ec, shade #9c908d, gloss 0 |
| Limbs | even black tubes without elbows; mitten hands | ink #0b0708 |
| Hair | dark base, 3-5 lighter strokes along each lock, stray single hairs outside the contour | #402d23 with #ab9a8d |
| Story props on the body | clothes pegs, pencil behind the ear, bangles, a biscuit in the pocket: one glance tells the role | - |

**Build it:** `puppet({...})` in `engine/cutout.js`. `card()` paints a canvas, grows the border, makes a soft relief from the outline and lets the card catch sun, shadow and fog. `ink: true, edgeCol: '#0b0708'` gives the thick black contour; the default is our torn paper edge.

> **Character sheet prompt.** Character sheet, flat hand-inked paper-card figure of [ROLE, AGE], front, three-quarter and back view plus six heads: neutral, tired, suspicious, delighted, shouting, asleep. Circular matte paper-white head, thick uneven black contour, hairline white keyline inside it, ring eyes with heavy upper lids, noodle-thin black limbs with mitten hands. Clothes filled with a real scanned [FABRIC] in [COLOUR] with visible weave and stitched seams. Three small objects on the body that tell the job: [A], [B], [C]. Even neutral light, plain grey background, no shadow, no text.

## The hero prop: blue glass

Electric blue (#9ed0f6 where light passes, #023d68 where it is deep), one white painted ring at 80 % of the height, faceted base, thick rim. It is the only object with real gloss and the only cold colour. Behind the water a second picture of the face appears, upside down, and grows with the water line.

**Build it:** `waterGlass({ level, flip: [-1, -1], zoom: 3, aim: [face] })` and `stream()` in `engine/glass.js`; call `update({ level, t })` once per frame after `look()`.

> **Prop prompt.** Extreme macro advert shot of a faceted blue drinking glass on wet black granite, water rising inside, a thin twisting stream entering from above. Inside the water a second, upside-down, softly warped image of the [CHARACTER] behind it. Bright window behind the glass so the liquid glows from within. One white painted ring near the rim. Mirror image of the glass in the wet stone. Warm round bokeh in the background. 70 mm lens, focus on the front wall of the glass.

## Surfaces

| Surface | What you see | In our engine | Prompt words |
|---|---|---|---|
| Plaster wall | uneven stains, a hairline crack or a scribble, no pattern repeat | `mat({s:1.1, fine:7, lo:.72, hi:.98, grime:.42, bump:.004}, colour)` | hand-trowelled lime plaster, tea-coloured stains, one hairline crack |
| Tiled corridor | long vertical reflections, roughness changes from tile to tile | `mat({s:1.2, lo:.10, hi:.46, grime:.35})` with a tile picture | waxed old floor tiles, streaky reflections of the doorway |
| Hospital floor | almost black green, only the lamps and the door mirror in it | `lo:.05, hi:.3`, dark base colour, low camera | polished dark green linoleum, wet-looking, long light reflections |
| Corduroy sofa | fine vertical ribs, 3 % of the crop wide, soft and matte; lit #e39a70, shade #a57555 | cloth preset plus a rib picture at 1 cm | worn terracotta corduroy with piping, sagging cushions |
| Knit cap | ribs follow the head, light catches each row; the shade side falls to nearly black | drawn ribs on the card, relief 1 | chunky ribbed emerald wool, single fibres in the rim light |
| Plaid towel | crossed threads, frayed end | drawn weave and a row of single threads outside the edge | thin cotton towel, beige check, frayed fringe |
| Carpet | dark pile, sparkles only where the sun lands | `lo:.9, hi:1, bump:.01` | dark red wool carpet, deep pile, crumbs, tiny toy cars |
| Black counter | mirror-dark, drops | clearcoat 0.8, roughness 0.03-0.26 | wet black granite, beads of water |
| Yellow house | model-railway house: crisp facade, green shutters, flower boxes | boxes with real depth in every window | miniature chalet model, tilt-shift, crisp noon shadows |

Contrast is the constant: lit parts are 5 to 17 times brighter than their own shaded parts. If your ratio is under 3, the scene looks like a cartoon again.

## Sets

> **Corridor.** Narrow Indian flat corridor, one-point perspective, camera at chest height. Off-white plaster, coat hooks, exposed pipes, louvred doors, a red gas cylinder, a waist-high stack of old newspapers, umbrella on a nail. A single blown-out doorway at the far end lights everything from behind; wet-looking tiles carry the reflection to the lens.

> **Old living room.** Brown-amber 1990s living room, wooden sofa with striped cushions, radio on a turned table, bare wall. Low sun through venetian blinds paints diagonal stripes; the rest falls to near black. A glossy table edge is close to the lens, out of focus.

> **Hospital at night.** Dark bottle-green corridor, wax-polished floor, row of tiny wall bulbs, double doors with round windows glowing. Three people asleep on a bench, small in the frame. When the door opens a slab of white light runs down the floor.

> **Town and time.** Miniature hill town with hundreds of small houses, locked aerial camera, snow mountains in haze. Same frame four times: green summer noon, night with lit windows, orange autumn, fresh snow. Giant solid letters stand on the hill and take the same light. (Make one picture, then edit only season and light, so no building moves.)

## Light recipes

| Name | Recipe | Use |
|---|---|---|
| Blind sun | one hard sun, 15-25 degrees high, from the side, through slats 4 cm apart; no fill from the front; ratio 15:1 | memory, tension, romance |
| Doorway glow | only light source is a white door far behind; faces get a weak bounce | heroes, titles, entrances |
| Sliding sun | the pattern moves 1 m in 2.5 s while nothing else does | a look, a decision, a change of heart |
| Nursery window | the lit window in the wall is the lamp | reveals inside one shot |
| Product backlight | bright soft window behind a liquid, white card in front | any glass, bottle, gem |

## Motion rules

- Heads arrive late: body first, head 2-3 frames later, hair and braid 3-5 frames after that.
- A stop overshoots by 5-8 % and settles in 6 frames.
- Fast moves are smears: four blurred frames, then a sharp pose held for at least 8 frames.
- Handheld means a slow drift of 1-2 cm with one small bump, not a constant tremble.
- Faces change by swapping drawings between two frames; nothing melts from one shape into another.

> **Motion prompt add-on.** Snappy pose-to-pose cut-out animation, held poses with single-frame drawing swaps, late-following hair and cloth, camera moves smoothly while the characters move in steps. The sun pattern slides slowly across the room.
