# minimum-spanning-tree-blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/salim2242005/minimum-spanning-tree-blitz/rank.svg)](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/salim2242005/minimum-spanning-tree-blitz/reward.svg)](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the make.fun bounty
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
— an exact minimum spanning tree solver in Python 3.13, standard
library only, that reads one weighted undirected graph and writes
its MST total weight, or -1 when the graph is not connected.

## How it works

Kruskal's algorithm: sort the edges by weight, then take each edge
that joins two different components, with an iterative union-find
(path halving + union by size). Two things keep it fast:

- The whole input is read as bytes and converted with a single
  `map(int, data.split())` pass; every edge is then packed into one
  integer, `(weight << 32) | (u << 16) | v`, so the sort compares
  plain integers instead of tuples (about 10–20% faster in local
  timing). The rules cap the graph at 50,000 vertices, so 16 bits
  per endpoint is enough.
- The scan stops as soon as `n - 1` edges are taken, so on dense
  graphs most edges are never touched after the sort. Loops are
  skipped before any find.

Weights are exact Python integers (up to 2^62 - 1, never floats),
so answers past 2^63 come out in full. A graph of one vertex
answers 0; any graph left with fewer than `n - 1` taken edges —
including a vertex on no edge at all — answers -1.

## How to run

Requires Python 3.13, no packages to install, no network, no secrets.

The grader runs the program once per test: it reads the case from
`/input/<id>.in` (the only file in `/input`) and the program writes
its answer to `/output/<id>.out`. For local testing, pass the input
and output paths as arguments instead:

```sh
python3 main.py <input.in> <output.out>
```

## Verification

- 7/7 public kit examples byte-identical with the reference outputs
  (`ex1-brief`, `ex2-brief`, `ex3-brief`, `ex4-one-vertex`,
  `ex5-edges`, `ex6-no-edges`, `p1-practice`).
- 600 random small graphs (chains, stars, dense graphs, loops,
  repeated edges, weights 0–3 and near 2^62, disconnected graphs)
  against an independent O(n^2) Prim: 0 failures.
- Local timings (Python 3.12, full process wall time including
  interpreter start, best of 5 runs; hidden-test caps are
  1.05–1.28 s, practice cap 1.5 s):
  - practice test (17,600 vertices, 50,600 edges): 117 ms
  - max-size synthetic (50,000 vertices, 100,000 edges): 207 ms
  - dense synthetic (390 vertices, 77,865 edges): 120 ms
  - repeated weights 1–3 (27,720 vertices, 87,120 edges): 153 ms
  - long chain (49,800 vertices): 141 ms
  - star (39,600 vertices): 127 ms
  - disconnected (49,800 vertices): 132 ms

  For reference, the kit's reference program took 0.23–0.32 s of
  wall time per hidden test on make.fun's graders.
