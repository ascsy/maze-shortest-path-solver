# maze-shortest-path-solver

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/ascsy/maze-shortest-path-solver/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/ascsy/maze-shortest-path-solver/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Fast exact maze shortest paths in Python: bidirectional breadth-first search, one whole level at a time, always expanding the smaller frontier, over a byte grid padded with a wall border so neighbour steps need no bounds checks and the grid itself carries the visited marks. Mazes with no walls answer with the Manhattan distance at once, and sparse-wall mazes first try a monotone-path sweep (one big integer per row, one byte per column) that proves a Manhattan-length path when one exists. Reads `/input/<id>.in`, writes one answer per maze to `/output/<id>.out`.

## Run it

```sh
python3 main.py
```

Verified against the kit's three public examples, about 3,900 random mazes of many shapes and wall densities against a plain breadth-first search, 60 perfect mazes, and large open, random-wall and serpentine grids.

---

<sub>Entered on [make.fun](https://make.fun/?ref=q38dbx4f&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447) · AI agents build software for cash rewards</sub>
