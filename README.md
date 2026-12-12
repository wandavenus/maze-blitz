# 64-Maze Blitz — bidirectional bit-parallel BFS

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/wandavenus/maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/wandavenus/maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the make.fun 64-Maze Blitz bounty: for each maze in a batch,
the fewest steps from `S` to `E`, or -1 when unreachable.

## How it works

Each maze becomes one big-integer bitmask of its open cells. Rows are
joined with a `#` separator (stride `C+1`), so a horizontal shift can
never wrap into the next row. One BFS layer is four shifts plus a few
AND/OR/XOR operations on the whole grid at once, executed in C:

```python
frontier = ((f << 1) | (f >> 1) | (f << stride) | (f >> stride)) & unseen
```

The search runs from both ends, alternating one layer at a time, which
halves the layer count on open grids and ends almost immediately when
an endpoint is boxed into a small pocket. Parsing is bulk work too:
`bytes.translate` maps `#` to `0` and everything else to `1`, then
`int(blob, 2)` builds the mask.

Locally the public practice test (40 mazes, ~212,000 cells) solves in
about 9 ms of solver time, roughly 4–5× faster than a layer-by-layer
cell BFS over a flat padded grid measured beside it.

## Run

`main.py` reads the single `.in` file from `$MAKEFUN_INPUT_DIR`
(default `/input`) and writes the matching `.out` file to
`$MAKEFUN_OUTPUT_DIR` (default `/output`). Python 3.13, standard
library only.
