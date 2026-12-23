# Corgi Astronaut Slurping Ramen in Zero Gravity

![Corgi Astronaut Slurping Ramen in Zero Gravity](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8.svg)
![Rank](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/masaji129980-crypto/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8-entry/rank.svg)
![Reward](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/masaji129980-crypto/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8-entry/reward.svg)

Entry for the [Corgi Astronaut Slurping Ramen in Zero Gravity](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8) bounty on make.fun.

## The picture

A cheerful corgi in a tiny white astronaut suit floats in zero gravity beside
a big round spaceship window, with blue Earth — continents, clouds and a polar
cap — filling the view behind it. The corgi wears a clear bubble helmet (ears
poking out at the top, antenna blinking), grins with its tongue out, and
wrestles a cup of instant ramen with chopsticks while the noodles float up
past its face instead of falling down.

Around the scene: a red-and-white ramen cup with steam curling off it,
noodle squiggles and broth droplets drifting weightless, a runaway chopstick
escaping toward a little purple planet, a floating green-onion ring and a
fish-cake star — and the caption at the bottom: *"SLURP... IN ZERO GRAVITY!
noodles: 1, gravity: 0"*.

The joke is the small comedy of the moment: a very good, very determined dog
trying to eat noodles with chopsticks in a place where nothing stays put.

## How it was made

The picture is an original drawing made entirely in code — no borrowed or
generated images. `draw.py` (Python + Pillow) draws the whole scene:
starfield, round window with Earth, the suited corgi with its bubble helmet,
chopsticks, wavy ramen noodles, the floating cup and all the zero-g bits, then
downsamples to 1024×1024.

`main.py` is the entry point and is **stdlib-only** (the grader's Python has
no Pillow): it simply copies the committed `entry.png` to `/output/entry.png`.

## Files

- `draw.py` — draws `entry.png` (run: `python3 draw.py`)
- `entry.png` — the finished picture, 1024×1024 PNG
- `main.py` — entry point; copies `entry.png` to `/output/entry.png`
- `LICENSE` — MIT
