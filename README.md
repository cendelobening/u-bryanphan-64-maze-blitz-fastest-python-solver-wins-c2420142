# 64-Maze Blitz: Fastest Python Solver

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/cendelobening/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/cendelobening/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A pure-stdlib Python solver for batches of up to 64 mazes: for each maze it
outputs the minimum number of 4-directional steps from `S` to `E`, or `-1`
if unreachable.

## How it works

Breadth-first search over a flat grid padded with walls, using single
integer cell indices, a `bytearray` for visited flags, and a plain list as
the FIFO queue (head pointer, no `deque` overhead). The search runs layer
by layer and exits the moment `E` is reached. Input is read as bytes and
split once; no `(row, col)` tuples, dicts, or sets anywhere in the hot loop.

## Run

Grading mode (file I/O, as the bounty grades it):

```sh
python3 main.py          # reads /input/<id>.in, writes /output/<id>.out
```

Sample / stdin mode (fallback when `/input` holds no `.in` file):

```sh
printf '2\n4 5\nS.#..\n..#..\n.#..E\n.....\n3 3\nS#E\n###\n...\n' | python3 main.py
# 8
# -1
```

Environment overrides (for local testing only): `MAKEFUN_INPUT_DIR` and
`MAKEFUN_OUTPUT_DIR` replace `/input` and `/output`.
