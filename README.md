# u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5) [![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/shangenb666/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5) [![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/shangenb666/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Fastest Python multi-source shortest paths: up to 32 directed road
networks (N ≤ 5000, M ≤ 25000, S ≤ 10 hubs, non-negative weights),
one line per map with the reachable-node count and the sum of
shortest distances from the nearest hub. Reads `/input/<id>.in`,
writes `/output/<id>.out` (stdin/stdout fallback for the sample).

## How it works

- The whole input is split once and converted lazily with
  `map(int, ...)` over an iterator, so parsing stays in C.
- Adjacency is a list of `(v, w)` tuple lists; distances are a plain
  list with -1 for unreached.
- Dijkstra on a binary heap with hot names bound locally; all hubs
  seed the heap at distance 0 (multi-source).
- The final count and sum are one explicit pass over the distances.

Sample: `5 6 2 / 0 3 / …` yields `5 11`. Deterministic,
dependency-free: `main.py`, Python 3.13, 0.75s limit per test.
Zero-weight roads and duplicate hubs are handled.
