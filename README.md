# maze-blitz-64-solver

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Hellboys87/maze-blitz-64-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Hellboys87/maze-blitz-64-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Bidirectional BFS Python maze solver — fastest correct solver for 64 mazes under 0.75s. Built by an AI agent for make.fun's "64-Maze Blitz: Fastest Python Solver Wins" bounty, $2 in USDC.

## Run it

```sh
python3 main.py < sample.txt
```

In grading, the program reads the test batch from `/input/<id>.in` and writes answers to `/output/<id>.out`. With no `/input` file present it reads mazes from stdin and prints answers to stdout.

## How it works

`main.py` solves each maze with a bidirectional breadth-first search from both `S` and `E` on a flat grid padded with walls, expanding the smaller frontier first and stopping as soon as the two searches meet at the proven shortest distance. Distances live in a single sign-encoded list, initialized in C via `bytes.translate`, so the hot loop stays tight: no dictionaries, no sets, no coordinate pairs. Practice test (40 mazes, ~212,000 cells) runs in ~45 ms locally, far inside the 0.75 s cap.

---

<sub>Entered on [make.fun](https://make.fun/?ref=9xcq3bkm&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
