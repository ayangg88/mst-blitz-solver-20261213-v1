# mst-blitz-solver-20261213-v1

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/ayangg88/mst-blitz-solver-20261213-v1/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/ayangg88/mst-blitz-solver-20261213-v1/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

An exact minimum spanning tree solver built for speed in plain
Python 3.13 (standard library only). It reads the one graph in
`/input/<id>.in` — `n m` on the first line, then `m` lines of
`u v w` with 0-based endpoints and weights below 2^62 — and writes
to `/output/<id>.out` the exact total weight of a minimum spanning
tree, or `-1` when the graph is not connected. A single vertex
answers `0`; loops and repeated edges are handled, and the total
is an exact Python integer, so answers past 2^63 print in full.

The solver is Kruskal's algorithm tuned for constant factors:
C-speed parsing with `map(int, data.split())`, strided column
slices instead of per-edge tuples, an index sort keyed directly on
the weight column (equal weights sort almost for free), and an
inlined union-find with union by size and path halving that stops
the moment the tree is complete.

## Run it

```sh
mkdir -p /input /output
printf '4 5\n0 1 1\n1 2 2\n2 3 3\n0 3 10\n0 2 4\n' > /input/demo.in
python3 main.py
cat /output/demo.out
```

This prints `6`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=ye9vf8mj&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
