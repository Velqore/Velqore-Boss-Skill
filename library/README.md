# Shot library

Our best shots in three layers: 31 of them as full spatial prompts (`hero-shots.json`, table below), the real recorded cameras and lights of the 3D films (`cameras/`), and measured cuts, moves, light and colours of 9 films (`measured/`).

**Scripts** in the house style live in `scripts/`: `phone-mein-sheher` is a draft with open facts; the finished model is `examples/dadi-ka-sawaal-1/script.json`.

| Job | Shot | Film | The idea to reuse |
|---|---|---|---|
| hook and loop | `gardner-frame-loop` | The Empty Frames (Gardner) | Frontal on one empty golden frame. The camera goes into the empty frame; the inside is the next scene. |
| the crime | `gardner-tape` | The Empty Frames (Gardner) | Two bound figures under the missing picture. A knife line of light runs around the canvas. |
| explain a system | `antwerp-dial` | The Sandwich (Antwerp) | Vault door with ten rings. the number ten is seen, not read. |
| explosion of value | `antwerp-diamonds` | The Sandwich (Antwerp) | Diamonds burst towards the lens. One stone turns and shows the thief upside down. |
| hook and loop | `kerala-hole` | The Rs 400 Phone (Kerala) | Doll-house cutaway: two floors at once. start on the result, then rewind to the cause. |
| make a big number felt | `kerala-calls` | The Rs 400 Phone (Kerala) | Two million phone calls as lights. Dive at the red one. |
| introduce a fighter | `gods-bridge` | Indra vs Thor | Hero low against the moon. Weapon lights up the underside of the chin. |
| stand-off | `gods-split` | Indra vs Thor | Diagonal split, two close-ups. Both push against the line; it bends towards the weaker one. |
| the hit | `gods-ink-hit` | Indra vs Thor | Impact frames in pure black and white. contrast replaces loudness: no bang needed. |
| build a world in one shot | `aura-street` | Aura Town Ep 1 | Street at head height, numbers float over every head. Nobody sees the zero. |
| reveal from below | `aura-scan` | Aura Town Ep 1 | Straight up from the floor of the machine. It runs out of digits. |
| host talks to you | `gora-bridge-talk` | Ek Jahaaz, Do Khareedar | Host three-quarter, one prop, one screen. Back to the lens for the point. |
| turn a statistic into a thing | `gora-haveli` | Ek Jahaaz, Do Khareedar | Glass tank in the middle of a mansion shows the gas level. one number, one physical object, one comparison mark. |
| the shock | `gora-empty-pit` | Ek Jahaaz, Do Khareedar | The host stands at an empty hole. silence and an empty object beat any alarm sound. |
| show a choice | `gora-two-phones` | Ek Jahaaz, Do Khareedar | Two ringing phones, one host between them. Both ring together, he looks at us. |
| satisfying process | `map-suitcase` | Europe in India (Short) | Looking down at India as an open suitcase. true equal-area sizes; India never covered. |
| cause and effect | `map-pulled-block` | Himalaya gone (Short) | A mountain range is lifted out like a drawer. Frost creeps over the plain, city by city. |
| follow a line | `map-walk` | India to Europe on foot (Short) | Side view along the route. A gate drops onto the line: locked border. |
| open on the world | `map-orbit` | 26 Wins of 2026 (Gora) | Fall from orbit onto one glowing country. First pin lands. |
| one deal, one door | `door-explainer` | India trade doors | Wooden door opens on the result. Door swings, light runs over the floor to us. |
| the punchline face | `paper-dadi` | Ek Chaabi (made with this skill) | Grandmother fills the frame, bars of light cross her. camera and light run at 30 frames, puppets at 12: that is the handmade feeling. |
| time jump without a title | `paper-lapse` | Ek Chaabi (made with this skill) | A key on a nail, nine days in a second and a half. Stops at noon. |
| reveal: it is code | `promo-apart` | Promo: Velqore Boss Skill | Room as an open stage model. A flat picture turns out to be a place: the strongest way to explain depth. |
| any video is a closed door | `promo-door` | Promo: Velqore Boss Skill | The finished picture as a double door with a play-button keyhole. The play button is a keyhole; the metaphor explains the product without a sentence. |
| proof: this film made itself | `promo-rewind` | Promo: Velqore Boss Skill | This film runs backwards on a screen inside itself. The film contains itself, so the claim proves itself. |
| payoff: the key has a lock | `promo-lock` | Promo: Velqore Boss Skill | Brass padlock on a studded door. An object from an earlier story comes back and finally makes sense. |
| address | `promo-hall` | Promo: Velqore Boss Skill | Doors open on a hall of glowing films. Name and address stand still while the background moves. |
| product entrance | `ad-burst` | Boss One NYC (car advert) | The car drives out of steam and through its own name. Fast, slow, fast: the slow part sells it. |
| three reasons to want it | `ad-freeze` | Boss One NYC (car advert) | The world stops, one camera move, three short lines. Silence after noise makes people look. |
| release | `ad-bridge` | Boss One NYC (car advert) | Low on the road, the car shoots into the arch of the bridge. A tall thing makes a fast thing faster. |
| the punchline | `ad-dadi` | Boss One NYC (car advert) | Over the halo: one small grandmother stops the car. The strongest is stopped by the softest. |

## Rhythm of our films

| Film | Seconds | Shots | Average shot | First cut at |
|---|---|---|---|---|
| antwerp | 33 | 7 | 4.68 s | 8.62 s |
| aura-town | 61 | 22 | 2.78 s | 4.47 s |
| gardner | 30 | 6 | 4.96 s | 2.79 s |
| indra-thor-1 | 42 | 31 | 1.36 s | 1.12 s |
| indra-thor-2 | 41 | 18 | 2.28 s | 2.38 s |
| kerala | 30 | 3 | 10.0 s | 21.25 s |
| map-europe | 22 | 3 | 7.4 s | 11.3 s |
| map-himalaya | 24 | 1 | 23.67 s | 23.67 s |
| map-walk | 24 | 5 | 4.9 s | 6.3 s |

## Use one

```bash
python3 scripts/spatial.py prompt library/hero-shots.json --shot paper-dadi        # text prompt
python3 scripts/spatial.py three  library/hero-shots.json --shot gora-haveli      # camera, light and positions for the engine
```

Change the subject, keep the geometry. If you use the same geometry twice in one film, the second one must break it.

## Recorded cameras

| File | What is in it |
|---|---|
| `cameras/antwerp.json` | 1 shots with start, end, move, lens, lights |
| `cameras/aura-town.json` | 20 shots with start, end, move, lens, lights |
| `cameras/ek-chaabi.json` | 8 shots with start, end, move, lens, lights |
| `cameras/ek-jahaaz.json` | 99 spoken lines with camera at start, middle and end |
| `cameras/gardner.json` | 1 shots with start, end, move, lens, lights |
| `cameras/kerala.json` | 7 shots with start, end, move, lens, lights |
| `cameras/map-europe.json` | 4 shots with start, end, move, lens, lights |
| `cameras/map-himalaya.json` | 3 shots with start, end, move, lens, lights |
| `cameras/map-walk.json` | 6 shots with start, end, move, lens, lights |
