# Making a new video

Three videos a day, so the channel can qualify for monetization (the owner's
goal), in Central European time: 9:00, 15:00 and 21:00. All are made and uploaded
in one run just after 9:00: the first public, the others private with `publishAt`.

Monetization rules of thumb (avoid mass-produced, template-like content):

- Quality over quantity: 45 to 60 seconds, a real plot with setup and payoff.
- Vary each video: different story structure, sets, characters, camera work,
  narrator viewpoint and title pattern. Do not start every script or title the
  same way. Add new sets or props regularly.
- No shock made only to disturb, no misleading titles, no copied content.

- **"In this town..."**: `stories/NNN-name.json`. A strange town rule, a
  first-person scary story and a twist. About 1 minute, night sets.
- **"What if...?"** (see the line-up):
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

Daily line-up (change the mix when the channel's results suggest it):

- **9:00, night style** (no `style` field): scary "In this town" story.
- **15:00, classic style** (`"style": "classic"`, file
  `stories/classic-NNN-name.json`): yellow round-headed characters, white captions,
  bright warm sets and a heartfelt story with an emotional twist.
- **21:00**: alternate "What if...?" (facts checked, see step 3) and a trend-inspired
  original (file `stories/trend-NNN-name.json`).

Trends are inspiration only: no copied scripts, characters, brands, real people,
music or footage, no made-up news, and no dangerous challenges.

Night style (the owner wants the style of Roblox "In this town" videos): rounded blocky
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
