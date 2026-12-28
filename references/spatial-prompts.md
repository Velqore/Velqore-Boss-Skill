# Spatial prompts

A normal prompt says *what* is in a picture. A spatial prompt also says **where** every thing stands, **how far** it is from the lens, **where the light comes from** and **when** each thing happens. That is the difference between "a boy in a room" and a shot.

Contents: the format, how to fill it, turning it into prompts, what the checker looks for, examples.

## The format

One JSON file per film. Boxes are `[left, top, right, bottom]` in 0-1 of the frame. `z` is metres from the lens. Times are seconds.

```json
{
 "title": "Ek Chaabi", "frame": {"w": 1080, "h": 1920, "fps": 30},
 "look": {"material": "...", "palette": ["..."], "finish": "...", "avoid": "..."},
 "shots": [{
  "id": "s04", "t": [7.0, 9.4], "job": "the punchline face", "place": "old Indian room",
  "camera": {"shot": "Medium close-up", "height": 0.98, "angle": "level", "fov": 40, "pitch": 0,
             "move": "pop in 28 cm in 0.3 s, then creep", "hand": 0.9, "focus": "dadi", "blur_px": 13},
  "layers": [
    {"id": "dadi", "what": "paper grandmother, arm out", "z": 1.6, "box": [0, 0.36, 1, 1], "face": [0.12, 0.44, 0.74, 0.74]},
    {"id": "wall", "what": "plaster wall, photo, calendar", "z": 2.9, "box": [0, 0, 1, 1], "sharp": false}],
  "light": {"from": "left", "key": "low sun through an iron grille", "pattern": "bars and a flower", "colour": "#ffdca0",
            "ratio": "9:1", "change": "the bars slide over her face on the key word"},
  "air": "dust in the beam",
  "action": [[0, "she snaps up"], [0.6, "freeze, only the light moves"]],
  "text": [{"say": "Khabardar!", "box": [0.28, 0.745, 0.72, 0.795]}],
  "sound": ["soft thud", "paper"], "out": "hard cut", "why": "camera at 30 frames, puppets at 12"}]
}
```

| Field | Write | Why it matters |
|---|---|---|
| `job` | the reason the shot exists, in five words | a shot without a job is cut |
| `camera.height` | metres, or words such as "child's eye" | height decides who has power |
| `lens` or `fov` | 24-28 mm rooms, 35-50 mm people, 70-100 mm objects. `fov` is vertical, in degrees | changes how rooms and faces feel |
| `layers` | near, middle, far: aim for one soft thing within 0.8 m of the lens | depth is what makes it look filmed |
| `face` | the box of the face, or `true` if the whole box is a face | text may never touch it |
| `light.from` | left, right, back, back left, front ..., top, below | must stay the same inside one place unless time passes |
| `light.ratio` | bright side against shaded side; 3:1 friendly, 8:1 film, 15:1 drama | flat light is the main reason AI pictures look cheap |
| `action` | `[second, what changes]`, one event about every 1-1.5 s | a still picture for 2 s loses people |
| `map`, `complete` | `"map": "india", "complete": true` after checking | see the India rule in shorts-playbook.md |
| `flat` | `true` for shots that are meant to have no depth | silences the depth check |

## How to fill it well

1. **Start with the last frame.** What should the viewer remember? Put that in `focus` and build the rest around it.
2. **Place the camera like a person.** "Knee height behind the table" beats "dynamic angle".
3. **One light story per shot.** Say what the light does while people talk.
4. **Name materials by how they were made and what happened to them.** "Hand-trowelled plaster, tea-coloured stains" beats "realistic wall". See materials.md.
5. **Give one thing a colour nothing else has.** That thing is the story.
6. **Say what must not be there.** Three to six items, all things that really went wrong before.
7. **Change one big thing per shot:** distance, height, light or speed. If two neighbours share all four, merge them.

## Turn it into something

```bash
python3 scripts/spatial.py lint   film/spatial.json                 # mistakes first
python3 scripts/spatial.py board  film/spatial.json board.jpg       # look at the blocking before drawing anything
python3 scripts/spatial.py prompt film/spatial.json --for video     # for AI video models
python3 scripts/spatial.py prompt film/spatial.json --for image     # for a still or a first frame
python3 scripts/spatial.py three  film/spatial.json --shot s04      # numbers for our engine
```

For **AI video models**: one shot per clip, first frame made as an image from the same spatial prompt, moves described as camera positions ("starts at the door, ends at her shoulder"), at most three timed actions. Never ask the model for letters; captions are added afterwards. Keep one frozen paragraph for the character and one for the room and paste them unchanged into every shot.

For **our engine**: `three` prints `look()`, `sunAt()`, `focusOn()` and the position and size of every layer in metres. Build the room once, then place shots in it.

For **objects**: `job`, one layer, `light` and `materials` are enough. See objects-web.md.

## What the checker looks for

Missing parts, boxes outside the frame, focus on something that is not there or is hidden, text on faces, text and subjects under the phone app's own buttons (top 11 %, bottom 20 %, right edge), captions longer than five words, everything at one distance, light that jumps sides, loud hits in the sound list, openings without words or change, India maps that are cropped, covered or not confirmed complete, overlapping times. "ERROR" must be fixed. "check" needs a decision: sometimes the rule is broken on purpose.
