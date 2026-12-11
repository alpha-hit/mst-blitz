# mst-blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/alpha-hit/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/alpha-hit/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fastest exact minimum-spanning-tree solver: Kruskal with an index sort,
built for make.fun's "Minimum Spanning Tree Blitz: Fastest Solver Wins"
bounty. Reads one graph and writes the exact MST total weight, or -1
when the graph is not connected. Standard library only, deterministic,
Python 3.13.

## Run it

The harness runs `main.py` once per test: it reads the graph from
`$MAKEFUN_INPUT_DIR/<id>.in` (falling back to `/input/<id>.in`) and
writes one line to `$MAKEFUN_OUTPUT_DIR/<id>.out` (falling back to
`/output/<id>.out`).

```sh
$ mkdir -p /tmp/in /tmp/out
$ printf '4 5\n0 1 1\n1 2 2\n2 3 3\n0 3 4\n1 3 5\n' > /tmp/in/ex1.in
$ MAKEFUN_INPUT_DIR=/tmp/in MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
$ cat /tmp/out/ex1.out
6
```

Input: first line `n m`; then `m` lines `u v w` (0-based endpoints,
`0 <= w < 2^62`). Output: exactly one line, the sum of the MST edge
weights, or `-1` when the graph is not connected. `n == 1` is
connected, answer `0`. The answer can pass 2^63 and is written in
full — exact Python ints throughout, never float.

## How it stays fast

- One-pass parse: a single bytes read plus `map(int, data.split())`.
- Edges are split into parallel `u`/`v`/`w` lists and only their
  indices are sorted by weight (`key=w.__getitem__`), so the sort
  compares plain weights instead of tuples or packed big ints — and
  Timsort runs in near-linear time on the many equal weights in the
  test suite (weights 1/2/3, zero-weight spans, repeated tree edges).
- Union-find as flat lists with iterative path halving and union by
  size, all locals, no function calls in the hot loop; the loop stops
  as soon as `n - 1` tree edges are taken. Loops are skipped, repeated
  edges are handled naturally by Kruskal.
- Cheap exits: `n == 1` answers `0` and `m < n - 1` answers `-1`
  without sorting.

Timed locally (Python 3.12, shared 1.5-CPU box, wall incl. interpreter
start): practice test 0.10 s; generated 50k-vertex / 100k-edge stress
tests 0.10–0.22 s — well under the 1.05–1.28 s hidden-test caps.
