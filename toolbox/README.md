# The toolbox: 22 outside skills behind one door

Our own engine draws films from nothing. These twenty-two do the rest: edit real footage, transcribe, cut silence, make shorts out of long videos, build videos from web pages or React, make games in any engine, design websites. Inside them are more than 200 single guides; `find` names the one you need.

```bash
python3 toolbox/toolbox.py find "remove the pauses from my podcast"
python3 toolbox/toolbox.py find "enemies are too stupid"
python3 toolbox/toolbox.py show ffmpeg-skill
python3 toolbox/toolbox.py install yt-dlp auto-editor
```

| # | Tool | Use it for | Licence | Here? |
|---|---|---|---|---|
| 1 | [yt-dlp](https://github.com/yt-dlp/yt-dlp) | a link to a file, for clips you own or may use | Unlicense | install |
| 2 | [Whisper](https://github.com/openai/whisper) | speech to text (we already use the lighter faster-whisper) | MIT | install |
| 3 | [FFmpeg Skill](https://github.com/kajisho5/ffmpeg-skill) | cut, join, reframe, loudness, export, each step checked | MIT | included |
| 4 | [Auto-Editor](https://github.com/WyattBlue/auto-editor) | take silence out of a long recording | Unlicense | install |
| 5 | [Ghost Editor](https://github.com/kurbaitaev/ghost-editor) | raw talking-head take to finished reel | MIT | included, without its media library |
| 6 | [Claude Shorts](https://github.com/AgriciDaniel/claude-shorts) | long video to several shorts | MIT | included |
| 7 | [HyperFrames](https://github.com/heygen-com/hyperframes) | videos from HTML, ready blocks, slides, rebuild a clip as a project | Apache 2.0 | included |
| 8 | [Remotion Skills](https://github.com/remotion-dev/skills) | videos in React, data-driven series | none stated | install |
| 9 | [Motion Skills](https://github.com/iart-ai/motion-skills) | motion direction, easing, charts, infographics, lower thirds | MIT | included |
| 10 | [Motion B-Roll](https://github.com/Barty-Bart/motion-graphics) | b-roll for speakers, product demos, cut-outs, free sound effects | MIT, sounds CC0 | included |
| 11 | [Video Director](https://github.com/mattypark/Motion-graphics-skill) | brief to finished motion film | none stated | install |
| 12 | [Three.js Skills](https://github.com/CloudAI-X/threejs-skills) | current three.js how-to | MIT | included |
| 13 | [3D Web Skills](https://github.com/Impertio-Studio/Three.js-Claude-Skill-Package) | 3D bugs and speed, physics, WebGPU, VR | MIT | included |
| 14 | [MotionClone](https://github.com/LPengYang/MotionClone) | copy the motion of a clip into a generated one (big NVIDIA card) | none stated | install |
| 15 | [Awesome Skills](https://github.com/zhuyansen/awesome-claude-video-skills) | a list of many more | CC0 | included |
| 16 | [Gamedev Skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | 83 guides: game feel, jumps, cameras, levels, genres, Godot, Unity, Unreal, Phaser, Roblox and more | Apache 2.0, keep `NOTICE` | included |
| 17 | [Game Design Hub](https://github.com/agent-skills-hub/agent-skills-hub/tree/main/skills/game-development) | 11 one-page overviews | MIT | included, only this folder |
| 18 | [Claude Code Game Studios](https://github.com/Donchitos/Claude-Code-Game-Studios) | work like a studio: concept, prototype, tests, release; genre mixes | MIT | included, without its automatic hooks |
| 19 | [Claude Code Game Development](https://github.com/HermeticOrmus/claude-code-game-development) | code patterns for single parts, fair ways to earn | MIT | included, the 21 game folders |
| 20 | [gstack-game](https://github.com/fagemx/gstack-game) | judge a game: feel, playability, balance, first minutes | MIT | included, usage log taken out |
| 21 | [Taste Skill](https://github.com/Leonxlnx/taste-skill) | websites with a shape of their own, checked at five widths | MIT, fonts OFL | included, without photo library and automatic hook |
| 22 | [Garden Skills](https://github.com/ConardLi/garden-skills) | pages in 25 known manners, showreels, sound made in code, figures | MIT | included, without `gpt-image-2` |

"None stated" means: the makers keep all rights, so we may use their files from their own page but not hand out copies. `install` fetches them at a fixed commit into `toolbox/external/`, which git ignores.

## How to work with it

1. **Our own way first** for anything that is drawn: story, map, host, object, moving type, small games. See routes A to C, E and F in `SKILL.md`. Our summaries `references/games.md` and `references/websites.md` come before the originals.
2. **One tool for each job.** `find` names it. Read only the `SKILL.md` it points to, not all of them.
3. **Paths.** Inside an included skill, "this skill's folder" is its folder in here. Ghost Editor writes its folder as `~/.claude/skills/ghost-editor`; use `toolbox/ghost-editor` in its place.
4. **Our house rules win** when a tool says something else: soft sounds, India complete, no copied footage, facts with sources, nothing published without a yes.
5. **No usage reports.** Before any HyperFrames command: `export HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1`. Skip its step that sends feedback.
6. **Updates are ours to decide.** Do not run the update scripts of included skills. To update: fetch the new version into an empty folder, read what changed, then replace the copy and the commit in `catalog.json`.

## Chains that work

| You have | You want | Chain |
|---|---|---|
| a 40-minute podcast | five shorts | `claude-shorts` finds and cuts, `references/edit-language.md` for the caption words, `scripts/qa.py` for the final check |
| a phone take with mistakes | a clean reel | `ghost-editor`, or simply `auto-editor` for the pauses and `ffmpeg-skill` for size and loudness |
| a reel you admire | your own film | `scripts/decode_video.py`, `decode_audio.py`, `decode_edit.py`, then route B |
| a reel you admire, as an editable project | the same structure with your content | `hyperframes/reverse-any-video` |
| a table of numbers | a moving chart | `motion-skills/chart-animation`, or our map and object scenes when the numbers belong to places or things |
| a talking head without pictures | b-roll on the right words | `motion-b-roll/motion-broll` or `motion-skills/talking-head-b-roll`; objects from route C |
| a finished film that sounds empty | a sound pass | our `soundkit.py` when it is our film, `motion-b-roll/sound-effects` for anything else |
| a film with characters | a game with the same characters | `studio/sprites.js`, `references/games.md`, `gamedev-skills/.../web-game-playtest` for the method of testing |
| a game that feels dead | life | `gstack-game/skills/feel-pass` names what is missing, `gamedev-skills/.../game-feel` has the numbers |
| an object, a film or a game | a page that shows it | `references/websites.md`, `taste-skill`, `studio/onefile.js` |
| a 3D scene that misbehaves | a fix | `3d-web-skills/threejs-errors-rendering`, then `threejs-skills` |

## What was checked before these came in

On 28 December 2026 all files were searched for scripts that pipe the internet into a shell, for instructions that hide things from the user, for keys and for hooks that start by themselves; nothing turned up. It was a search, not a line-by-line audit. Known behaviour to watch: HyperFrames usage reports (rule 5), Ghost Editor's daily update question and its posting module, model downloads on first use in several tools.

Numbers 16 to 22 went through the same search, and a second one for invisible characters. Taken out on the way in, and noted in each `SOURCE.md`: 19 hooks and a daily update check (18), a log of project, branch and user name in the home folder (20), a checker that started by itself after every answer (21). Several of these guides like to stop and ask after every step: ask the owner only what the owner must decide.
