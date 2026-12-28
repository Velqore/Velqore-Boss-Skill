# Materials: what makes a surface look real

Four things sell a material: **how rough it is and how that changes across the surface**, **small relief that catches a low light**, **dirt in the places where hands and cloths do not reach**, and **an edge that is not perfectly sharp**. Colour comes last.

## Recipes

`mat(preset or {…}, colour, roughness, metalness)` and `phy(…)` (adds clear coat) live in `engine/kit.js`. Noise is in metres, so the same numbers fit a wall and a matchbox. For objects under 10 cm multiply `s` by about 10 and divide `bump` by 5.

| Material | Engine | Prompt words |
|---|---|---|
| Old plaster | `mat({s:1.1,fine:7,lo:.72,hi:.98,grime:.42,bump:.004}, 0xcdb48a)` | hand-trowelled lime plaster, tea-coloured stains, one hairline crack |
| Oil-painted dado | `mat({s:1.4,fine:7,lo:.35,hi:.75,grime:.35,bump:.002}, 0x3f6b57)` | green oil-paint lower wall, brush marks, scuffs at knee height |
| Printed cement tile | `mat({s:1.2,fine:7,lo:.10,hi:.46,grime:.35}, 0xffffff,.4,0,{map})` | worn printed cement tiles, polished paths where people walk |
| Old wood | `mat('wood', 0x5a3419)` | dark teak, rounded edges, handle area rubbed bright |
| Aged brass | `mat('brass', 0xb9852f, .32, 1)` | old brass, brown in the grooves, bright on the edges people touch |
| Scratched steel | `mat('steel', 0xb9bec4, .3, .9)` | stainless steel with fine circular scratches |
| Rusty tin trunk | `mat({s:2,lo:.25,hi:.6,grime:.5,bump:.002,streak:.25}, 0x2f5d73,.5,.5)` | painted tin trunk, dents, rust runs below the hinges |
| Cotton, wool | `mat('cloth', c)` plus a weave picture | visible weave, pilling, a repaired seam |
| Paper card | `card()` in `cutout.js` | kraft paper, torn white fibres at the edge, slight curl |
| Skin on a puppet | card with a soft radial shade | matte paper, hatched blush |
| Wet stone | `phy({s:14,lo:.03,hi:.26,bump:.0002,wet:.7}, 0x08090a, {clearcoat:.8})` | wet black granite, beads of water, broken reflections |
| Glass with water | `waterGlass()` in `glass.js` | thick faceted glass, second bent picture inside the water |
| Ice, wet road, earth, stone | presets `ice`, `wet`, `earth`, `stone` | crushed ice with trapped air; wet asphalt with neon streaks; cracked clay |
| Glow (screen, neon, lava) | `glow(colour, 1.5-6)`, bloom .25-.4 | light source inside the picture, halo no wider than its own height |

## Light decides more than the material

- A flat card in a hard low sun looks better than a detailed model in soft front light.
- Give metal something to reflect: `env()` with one big and one narrow bright panel. A metal object in an empty studio is black.
- Put the sun 15-30 degrees above the horizon and let it pass through something: blinds, leaves, an iron grille.
- Target ratio lit to shaded: 8:1. Check it with `decode_materials.py` on your own still.
- Contact shadow size follows object size: `LK.aoR` about .16 for rooms, .02 for a drawer, or you get dirty halos.

## Three styles we own

| Style | Rules |
|---|---|
| **Kaagaz (paper people)** | torn cream edge, brass split pins at the joints, block-printed cloth, warm brown skin tones, flat faces with small ink marks; puppets move 12 times a second, camera and light 30 times; real room around them |
| **Gora world** | 3D cartoon host with soft skin and real cloth, sets that turn a number into an object, teal shadows and orange sun, one glowing prop |
| **Dollhouse heist** | everything in one unbroken camera move, cutaway buildings, faceless dolls, gold as the only light |

## Words that make AI pictures look cheap

"Hyper-realistic", "8K", "masterpiece", "trending", "cinematic lighting" on their own, "beautiful", "epic". Replace each with a fact: which lens, which light, which surface, what is broken.
