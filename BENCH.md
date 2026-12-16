# Benchmark

Method: a local copy of `main.py` with only the `/input` → `/output` paths
replaced by `/tmp` paths (committed version keeps `/input` → `/output`
exactly), run as `python3 -P -s main.py` with stdin closed, wall time
measured around the subprocess (includes interpreter startup, parsing,
solving, and writing output). Inputs generated with fixed seeds
(`random.Random(20261216)`); each map has a spanning chain plus random
directed roads, weights uniform in `[0, 1000000]`, so every node is
reachable and Dijkstra processes the full graph.

Environment caveat: measurements were taken on a shared VM under heavy
parallel load (load average 9–16, concurrent video renders), so run-to-run
variance is large and even the minimum is an upper bound on unloaded time.
Local Python 3.12.3 (grader: 3.13).

## Results (7 runs each)

### Single max map — 5,000 nodes, 25,000 roads, 10 hubs

Runs (s): 1.287, 2.920, 0.592, 0.663, 0.573, 1.119, 0.228
**min 0.228 s**, median 0.663 s (under load)

### Mixed — 12 maps, 80,000 roads total

One 5,000-node/25,000-road map (10 hubs) + eleven 2,000-node/5,000-road
maps (5 hubs each) = 80,000 roads, the top of the hidden-test range.

Runs (s): 2.589, 1.401, 1.003, 1.389, 1.191, 0.722, 2.704
**min 0.722 s**, median 1.389 s (under load)

Earlier run of the same inputs (before packed-heap optimisation, similar
load): single map min 0.473 s, mixed min 1.503 s — the packed-int inline
heap roughly halved best-case time.

## Correctness

- Edge cases (zero weights, self-loops, multi-edges, unreachable nodes,
  all-hubs, N=1/M=0, weight 1,000,000): match reference.
- 60 random small batches vs slow reference Dijkstra: all match.
- Mixed 80,000-road benchmark input vs reference: match.
