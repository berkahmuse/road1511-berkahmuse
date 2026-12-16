[![make.fun](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/c/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/berkahmuse/road1511-berkahmuse/rank.svg)](https://make.fun/c/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/berkahmuse/road1511-berkahmuse/reward.svg)](https://make.fun/c/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

# Road Networks — Fastest Python Shortest Paths (@berkahmuse)

Competition: https://make.fun/c/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5

Anchor (created before first write): `fa854b3182f11bbcff59a28bdf974c1d3ce5de20` round `34868657`

## Algorithm

Multi-source Dijkstra from all hubs per map, engineered for CPython startup
and per-edge overhead:

- **Single-pass parse**: the whole input file is read once and converted with
  `list(map(int, data.split()))`; maps are then consumed with an index
  pointer into that flat int list — no per-line parsing, no tuples.
- **CSR adjacency**: edges are stored in flat `head` / `to` / `wt` int lists
  (count out-degrees, prefix-sum, fill), built directly from the int list in
  two passes over the edge triples. No per-node list objects, no edge tuples.
- **Inline binary heap**: a hand-written binary heap over packed ints
  (`dist << 13 | node`, valid since node < 5000 < 8192), with hole-method
  sift-up/sift-down. `heapq` is never imported, saving its import cost on
  every run; packed keys make each comparison/swap a single int operation.
- **Fresh `dist` list per map** (`[INF] * n`), stale heap entries skipped by
  comparing against `dist[v]`. Zero weights, self-loops, multi-edges and
  unreachable nodes are all handled naturally; only reachable nodes count
  toward the reported count and distance sum.

`main.py` (repo root) reads the single file in `/input`, writes
`/output/<id>.out` with one `<reachable_count> <sum_of_shortest_distances>`
line per map. Python 3 stdlib only, deterministic.

## Verification

Checked against an independent slow reference Dijkstra (adjacency lists +
`heapq`) on:

- hand-written edge cases: single node/no edges, zero-weight edges,
  self-loops, multi-edges, unreachable components, all-nodes-are-hubs,
  max weight 1,000,000;
- 60 random batches (1–6 maps each, N ≤ 40, M ≤ 160, weights drawn from
  {0, 1, 2, 5, 100, 1000000}, 1–10 hubs) — all outputs identical;
- the full 80,000-road benchmark input — output identical to reference.

## Benchmark

See [BENCH.md](BENCH.md). Best observed wall times on a heavily loaded
shared VM (load average 9–16 from parallel renders, so these are upper
bounds): single max map (5,000 nodes / 25,000 roads) **0.228 s**; mixed
12 maps totalling 80,000 roads **0.722 s**, including interpreter startup,
parsing and file I/O.
