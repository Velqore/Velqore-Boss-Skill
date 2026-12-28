# Mistakes we made, so you do not have to

| What went wrong | Why | What to do |
|---|---|---|
| Six map shots cut or covered India | overlays were placed by eye | `guardIndia()` and `lint` |
| A label sat on the host's face | same | `guard()`; give `face` boxes in the spatial file |
| The host's head slowly tipped back | the same pose object was changed on every frame | return a fresh copy of a pose each time |
| A 2-hour render died at the tool's time limit | one long process | render in small parts, resume, run in the background |
| Changing one shot broke the joined film | the join list was overwritten | build the list from the parts and compare the frame count with the timeline |
| Loud hits gave people a headache | "impact" sounds | soft thuds only, contrast comes from the picture |
| Captions looked like translations | small grey text at the bottom | big, two to four words, the spoken word is marked |
| Voices did not fit the pictures | first voice that worked was kept | cast each role, compare three voices on the same line |
| Dark smudges around small objects | contact shadow size made for rooms | scale `LK.aoR` with the scene |
| White squares floating in front of the lens | dust too close to the camera | drop dust within 45 cm of the lens, use a round soft sprite |
| Metal looked black | nothing to reflect | `env()` with bright panels |
| Sunlight never reached the actors | window and sun angle did not line up | trace it: height falls by `up` for every metre travelled; stand the actor where the beam is |
| The object floated when the drawer closed | it was not attached to the drawer | tie children to the thing that carries them |
| Two short captions from different speakers merged | joining ignored the speaker | join only inside one line |
| Films in 2D canvas gave no camera data | the recorder looks for a 3D camera | use `decode_video.py` on the finished film instead |
| A model download hung behind a proxy | the fast download host was blocked | `HF_HUB_DISABLE_XET=1` |
| Speech tool crashed on the video file | a library mismatch | pass the sound as numbers instead of a file name (done in `decode_audio.py`) |
| The voice service dropped a connection and every line was lost | nothing was saved until the end | `speak.py` keeps finished lines; just run it again |
| One caption word stood alone after a comma | words were packed until full | phrases are now split evenly |
| A flat key was invisible from the front | seen end-on it is only a line | show thin objects from the side while they act |
| A label said "0 cameras" next to a drawn camera | picture and words disagreed | draw the virtual camera as light lines |
| A door opened on a white void | the reveal had no content | put the reward behind the door before you open it |
| The film pointed to a private repository | nobody checked the link as a stranger | open every address signed out before publishing |
| A caption from the last shot stood over the next one | it was timed by the voice only | `leaveWith(phrases, cuts)` |
| India was mirrored and cut inside a whip pan | the effect works on the finished frame, after the guard | `focusOut` before and `focusIn` after any shot with India |
| Hairlines ran across the whole world map | outlines that cross 180 degrees jump from edge to edge | `sheet()` unwraps them |
| A ship sprite covered the coast of Gujarat | the route ended in the harbour | stop it 5 % earlier |
| White words on a white web page | the page moved under the caption | a dark gradient under the words while the page is shown |
| The first half of a count looked wrong | the front row was cut by the frame, so 6 looked like 4 | if viewers can count it, show all of it |

## Cars, streets, sun in the lens

| What happened | Why | Fix |
|---|---|---|
| Letters on the car read backwards | half of the skin was wound the wrong way, so you look at the inside of the far side | mirrored halves need mirrored winding; look from the front, both sides must be closed |
| The same name appears twice, one behind the other | body and side pod shared one painted side view | one livery for the body, one for the parts in front of it |
| Green car looks cream, everything white | sun, haze and sky at full power into the lens | for shots towards the sun halve all three, contrast up |
| Smoke hides the product | camera flew through a cloud plane | clouds fade when the lens is closer than about one cloud size |
| A hard line where smoke meets the road | the plane goes through the ground | keep its middle at least .42 of its size above the ground |
| Road markings vanish in single frames, only at full size | one huge road plane: its depth is rounded so coarsely that it covers paint lying 6 mm above | cut big planes into pieces of about 6 m, paint 14 mm up, `cam.near` .12; look for single bad frames in the finished film, not only in small stills |
| Road looks like fur or water | bump and gloss noise too strong at a flat angle | bump 1 mm, roughness .62 to .84 |

## Speed

- Look at stills at scale .3-.4 first. Full size only when the picture is right.
- Three or four workers fit a machine with four cores.
- Switch off what a shot does not show: lens blur (`LK.aperture = 0`), bloom, extra lights.
- Run independent things side by side: sound while the picture renders, writing while both run.

## Words that nobody could read (December 2026)
- One wrong time in the cut list wiped the most important word of the film. The still looked fine, because the still before it had text. `leaveWith()` now prints `caption never readable: ...` for every word that is spoken less than .15 s before its phrase leaves. Read the output of the first still: no such line may be there.
- A line that lies on the edge of a hill disappears behind it as soon as the camera rises. Lines that carry meaning get `depthTest: false` and a high `renderOrder`.
- A model that shrinks onto a table keeps its ground, trees and yard. Put them in their own group and hide it.
- Lights remember. `sunAt()` of the last scene stays on in the next scene if that one does not set it, so the same second looks different depending on which worker drew it. Start every frame with `sunAt([.3, 1, .2], [0, 0, 0], 3, 8, 0)` and all lamps at 0.
- Check what the object in the title really was. The most repeated detail is not the best proven one.

## Green checks, broken game (rain-rally, December 2026)
- The first picture of a page can carry an older time than the script. A negative step asked for picture number -1 and the drawing stopped, but only on some starts. Clamp time on both sides, and test many fresh starts, not one.
- "Hammering gave 0 returns in 60 seconds" looked like a pass. In truth the first ball, which waits for the player, had been used up by an early tap and waited for ever. Read the numbers, do not only read *ok*.
- A bot found that blind hammering returned 32 balls a minute. Rules need an enemy: let one bot play well, one badly, one stupidly.
- 21 checks were green while the hero's thunderbolt was outside the picture, three moons stood in the sky and a word lay on the moon. Look at the screenshots.
- A mirrored background doubles everything in it. Draw moon, sun and people on their own.
