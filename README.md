# Maze Shortest Path

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Fast Python 3.13 maze shortest-path solver. Breadth-first search runs
flat over the raw grid bytes: walls and row-end newlines are pre-marked
as visited in C via `bytes.translate`, so neighbours are just `+-1` and
`+-stride` with no row/column arithmetic. Mazes in a test file are split
on the blank line between them; one answer line per maze, `-1` when the
exit is unreachable. Reads `/input/<id>.in`, writes `/output/<id>.out`;
with no `/input` it uses stdin/stdout for local testing.

## Run it

```sh
python3 main.py < sample.txt
```
