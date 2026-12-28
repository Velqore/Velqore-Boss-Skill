# Where this comes from

Claude Code Game Studios by the makers of https://github.com/Donchitos/Claude-Code-Game-Studios, commit `abc0de79d6ceb0b5d7aa693945849b3937afbe6a`, copied on 28 December 2026.
Licence: MIT, full text in `LICENSE`. The files are unchanged, but the folder `.claude/` is called `studio/` here, so that nothing in it registers by itself. Left out: the 19 hooks that run by themselves, the settings file, the status line and the daily check for updates.

Where a text says `.claude/x`, read `studio/x`. Steps that wait for a hook simply do not happen. For a real studio project, with hooks, fetch the original (`python3 toolbox/toolbox.py install game-studios`), read `settings.json`, and copy it into that game's own folder.
