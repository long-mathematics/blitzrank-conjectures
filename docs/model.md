# Model and scope

## Parameters and oracle

The main theorems concern Algorithm 1 with the scheduling rule specified in Conjecture 63 of [BlitzRank, arXiv:2602.05448v4](https://arxiv.org/html/2602.05448v4). There are $n\ge2$ original items, a fixed query capacity $2\le k\le n$, and a target $1\le m\le n$.

A hidden tournament assigns a directed edge to every pair of distinct items. Edges point from the preferred item to the other. A query contains at most $k$ items and returns every edge in their induced tournament. All answers come from the same hidden tournament.

The strongly connected components (SCCs) of a tournament have a unique total order. Valid outputs respect this order; members of one hidden SCC are tied. In the transitive case every component is a singleton, so the target is the ordinary ordered top $m$.

## Exact scheduler

Maintain the directed graph of revealed edges and its reachability relation. A vertex is resolved when it is comparable by reachability with every original vertex. On the condensation graph of the revealed SCCs, order the unresolved components by:

1. Number of predecessor SCCs.
2. Number of descendant SCCs.
3. Fixed vertex-ID tie rule.

Choose one representative from each of the first $k$ components, or all of them if fewer remain. The verifiers choose the least-ID representative. Stop once the $m$ vertices of smallest discovered in-reach are resolved.

The forest invariant shows that the resolved vertices form a common initial trunk. Removing that trunk conceptually subtracts the same predecessor offset from every remaining component, so it preserves the scheduling order. A residual component's predecessor count is its forest depth and its descendant count is its subtree size minus one, with **size measured in SCC nodes**.

The SCC weights record the numbers of original items for output accounting. They do not replace SCC-node counts in the scheduling keys of these theorems.

## Ranking and truncated-feedback oracles

On transitive inputs, a ranking oracle returning the true order of the queried items supplies exactly the same comparison information as their induced tournament. It may encode that order using only consecutive edges: transitive closure recovers the remaining edges. Therefore the transitive-input results and information lower bounds apply to either representation.

For a nontransitive induced tournament, a returned linear ranking does not in general disclose all pairwise edges. Its relation to a fixed hidden tournament must be specified separately. The all-tournament upper bounds in this repository use the full induced-tournament oracle.

An oracle that returns only its local top $r$ has a different answer alphabet. The entropy bound for that model is given in [selection_bounds.md](selection_bounds.md). Merely asking for a global top-$`m`$ answer does not change the full-ranking oracle's alphabet from $k!$ to $k!/(k-m)!$: tail comparisons remain available and can affect later queries.

## Comparison with the released code

The comparison uses the authors' repository at commit [`076018cf6153608203029e29562c36f50273b348`](https://github.com/ContextualAI/BlitzRank/tree/076018cf6153608203029e29562c36f50273b348), particularly:

- [`tournament_graph_sort.py`](https://github.com/ContextualAI/BlitzRank/blob/076018cf6153608203029e29562c36f50273b348/blitzrank/engine/algorithms/tournament_graph/tournament_graph_sort.py)
- [`tournament_graph.py`](https://github.com/ContextualAI/BlitzRank/blob/076018cf6153608203029e29562c36f50273b348/blitzrank/engine/algorithms/tournament_graph/tournament_graph.py)
- [`compare_oracle.py`](https://github.com/ContextualAI/BlitzRank/blob/076018cf6153608203029e29562c36f50273b348/blitzrank/engine/algorithms/tournament_graph/compare_oracle.py)
- [`types.py`](https://github.com/ContextualAI/BlitzRank/blob/076018cf6153608203029e29562c36f50273b348/blitzrank/engine/algorithms/tournament_graph/types.py)

The code's reach-count keys count **original vertices outside the current SCC**, rather than SCC nodes. It sorts original vertices using those keys and stable input order, then selects one representative per unresolved component. The two conventions coincide on transitive inputs when fixed IDs agree with that input order. They can differ once nontrivial SCCs occur.

The helper `make_edges_from_linear_order` encodes a ranking as consecutive edges. The base comparison-oracle interface can also return arbitrary edges; the presence of the ranking helper does not restrict every possible implementation to rankings. The default round cap of 50 is an operational limit; any mathematical termination assertion assumes a sufficiently large or disabled cap.

Consequently, the manuscript's all-tournament query bounds should not be transferred to the released implementation's weighted scheduling rule without a separate argument. No source files from that implementation are vendored here.

## Quantifiers in the conjecture

The [result and proof guide](conjecture_63.md) gives the version history, the quantitative separation and the dependence of the constant on query capacity.

Write

$$
\mathcal B(n,k,m)=\frac{n-1}{k-1}+\frac{m-1}{k-1}\log_k m.
$$

The fully uniform question asks for an absolute $C$ such that $Q\le C\mathcal B$ for all legal parameters and all hidden tournaments. This is stronger than either of the proved statements:

- For each fixed $k$, there is a $C_k$ valid for all $n,m$ and all tournaments.
- For each fixed $m$, there is a $C_m$ valid for all $n,k$ and all tournaments.

The [counterexample](../paper/uniform_counterexample.pdf) proves that $Q/\mathcal B$ is unbounded for this scheduler, even when all inputs are total orders. Both fixed-parameter statements hold. On $n=m=k^2$ the construction forces $\Omega(k\sqrt{\ln k})$ queries and $\mathcal B=3(k+1)$. The proof uses only transitive responses, so the distinction between SCC counts and original vertex counts never arises on these instances.
