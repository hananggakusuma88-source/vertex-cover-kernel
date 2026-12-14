# Minimum Vertex Cover: Fast Exact Graph Kernel

[![make.fun](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/hananggakusuma88-source/vertex-cover-kernel/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/hananggakusuma88-source/vertex-cover-kernel/reward.svg)

Exact minimum vertex cover for batches of up to 64 undirected graphs
(N <= 40), in pure Python 3.13 standard library. Entry for the
[make.fun bounty](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd).

## Approach

- Minimum vertex cover = N - maximum independent set, and a maximum
  independent set is a maximum clique in the complement graph.
- Bitmask branch and bound (Tomita-style) over the complement with a
  greedy colouring bound, seeded with a min-degree greedy independent
  set as a lower bound.
- Sparse graphs (m <= 2n) first try Koenig's theorem: if bipartite,
  the answer is the size of a maximum matching (Kuhn's algorithm) —
  this makes trees, forests, grids and bipartite graphs near-instant.
- Non-regular sparse/medium graphs are relabelled by ascending degree
  so low-degree vertices are coloured first, tightening the bound.

## Interface

Reads the batch from `/input/<id>.in` (or `$MAKEFUN_INPUT_DIR`) and
writes one integer per graph to `/output/<id>.out`
(or `$MAKEFUN_OUTPUT_DIR`).

## License

MIT
