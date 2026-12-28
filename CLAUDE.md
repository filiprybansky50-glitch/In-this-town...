# Making a new video

Both daily slots (9:00 and 17:00 Central European time) post "In this town..."
videos, each a different story. Both are made and uploaded in one run just
after 9:00: the first public, the second private with `publishAt` set to 17:00.

- **"In this town..."**: `stories/NNN-name.json`. A strange town rule, a
  first-person scary story and a twist. About 1 minute, night sets.
- **"What if...?"** (not scheduled; only if the owner asks):
  `stories/whatif-NNN-name.json`. A 3D simulation of "What if X happened for 5
  seconds?", with `"mood": "bright"`, a second-by-second countdown in each shot's
  `tag`, and one short fact in `stat`. 35 to 60 seconds, daylight sets, moving
  `props`. Ends by asking what to do next.

Steps:

1. Run `./setup.sh`.
2. Read every file in `stories/`. Write a new one with a different idea from all
   of them. Keep it original: no Roblox branding, no copied characters, mascots or
   stories from other creators.
3. For "What if" videos, check every fact and number against a reliable source
   and list them in `sources`. Cut anything you can't confirm. Don't show people
   how to do something dangerous.
4. Add new sets or props to `scene.html` when the idea needs them.
5. Check one still per shot (see README) for cropped heads or labels and
   overlapping characters. Then render, and check length, stills and audio level.
6. Commit the story and any scene changes to the default branch.

Look (the owner wants the style of Roblox "In this town" videos): rounded blocky
characters with detailed clothes and chunky hair, soft shadows, glowing lights,
misty nights, and one yellow-green caption word at a time. Give each character a
`top` ("hoodie", "puffer", "flannel" or "stripe"), hair and colours. Never use the
Roblox name, logo or real game assets in the video.

Music: `music.py` composes quiet background music for every video (creepy music box,
or upbeat when `mood` is "bright"; the melody changes per story). The owner wants it
in the background only, never loud: keep `music_db` at its default of -19 (dB
relative to the voice) or lower.

Defaults: voice `am_adam`, vertical 1080x1920, public, not made for kids.
This repository is public: never commit keys, upload links, account details or
finished videos.
