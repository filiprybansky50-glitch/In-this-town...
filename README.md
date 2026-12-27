# In this town...

Makes two kinds of short vertical 3D videos: scary "In this town..." stories, and
"What if...?" simulations (`stories/whatif-*.json`).

    ./setup.sh
    .venv/bin/python make.py stories/001-numbers.json   # writes out/001-numbers.mp4

- `stories/*.json`: one file per video (narration, camera, characters)
- `scene.html`: the 3D sets, characters and movements
- `make.py`: narration, captions, sound and final video
- `render.cjs`: draws the frames

`make.py STORY --audio` followed by `node render.cjs "$PWD/out/NAME" 0 1 prev`
gives one still per shot, for a quick check before the full render.
