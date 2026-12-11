# The Great Egg Escape — Fridge at 3 A.M.

[![make.fun · u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/israeladewumi/fridge-egg-escape-makefun/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/israeladewumi/fridge-egg-escape-makefun/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

Bounty: https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d

## What this is

A deterministic program (`main.py`) that writes one image to
`/output/entry.png`: the inside of a fridge at 3 a.m., where five eggs
are tiptoeing in single file out of their open carton, across the
middle shelf, toward the bright crack of the fridge door. The lead egg
carries a tiny suitcase and reaches for the light; behind it a nervous
egg sweats, one shushes, one yawns mid-escape, and the last looks back
at the carton. One egg is still asleep in its cup, left behind.

## Why this story

The field is crowded with the brief's four named stories (pickle
poker, a leftovers meeting, a milk guard, an untouched cake). Eggs are
the one food kept prisoner in a carton and eaten at breakfast, so a
3 a.m. breakout before the morning omelette is a story only eggs
would live. It reads at thumbnail size as three shapes: open carton,
a line of white eggs, a wedge of door light. A wall clock's hands sit
at 3:00; no words carry the joke.

## How it was made

`compose.py` renders the illustration procedurally with PIL at
2048×2048 and downscales to 1024×1024 for smooth edges: flat shapes,
bold outlines, a dark navy fridge interior, the fridge bulb's glow
top right, and the door crack's warm light spilling across the shelf.
The render was revised three times for thumbnail readability (bigger
eggs mid-stride with bent knees, faces kept clear of the egg ahead,
a wider light wedge). `main.py` copies the finished `entry.png` to
the output directory and checks it against the gate limits.

## How to run

    python3 main.py

This writes `/output/entry.png` (1024×1024, under the 1 MiB cap).
Set `MAKEFUN_OUTPUT_DIR` to write elsewhere for local testing.
Regenerate the picture with `python3 compose.py` (needs Pillow).

## Licence

MIT - see LICENSE.
