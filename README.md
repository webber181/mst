[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/webber181/mst/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/webber181/mst/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# Minimum Spanning Tree Solver

Fast pure-stdlib Python 3.13 solver for the exact total weight of a minimum spanning tree (or `-1` if disconnected) on undirected weighted graphs with up to 50,000 vertices, 100,000 edges, and exact 62-bit integer weights.

## Algorithm

- **Parsing**: Translates ASCII whitespace to commas and scans integers directly in C via `_json.make_scanner` with cyclic GC disabled and fast exit via `os._exit(0)`.
- **Dense graphs (`m >= 6 * n`)**: Uses Filter-Kruskal with quantile pivot sampling and C-level `itertools.compress` filtering, plus C-level `list.index` scanning when a single component remains as a singleton vertex.
- **General graphs**: Uses a density-gated isolated-vertex check (`5 * n <= 2 * m`), integer-key index sorting (`sorted(range(m), key=ws.__getitem__)`), and a single-array negative-size Union-Find with path splitting, cached root sizes, and same-parent fast skip.

## Usage

Runs once per test case with Python 3.13 (stdlib only): reads the single file `/input/<id>.in` and writes the exact integer answer (or `-1`) to `/output/<id>.out`.

```bash
python3 main.py
```
