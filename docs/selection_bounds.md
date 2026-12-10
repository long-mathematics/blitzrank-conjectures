# Pairwise selection and information bounds

The pairwise specialization of the scheduler in [BlitzRank Conjecture 63](https://arxiv.org/html/2602.05448v4) satisfies the conjectured query order on every hidden tournament. Its exact worst-case count is known here for targets of size one and two. A sharper formula for every target size remains a conjecture about this particular scheduler.

Write $n$ for the number of items, $k$ for query capacity, and $m$ for the number of items requested in order. Assume $n\ge2$, $2\le k\le n$, and $1\le m\le n$. Smaller rank means better. A query reveals comparisons; it supplies no numerical scores or elapsed times.

The complete query-bound proofs, including the extension to arbitrary tournaments and larger queries, are in [the manuscript](../paper/query_bounds.tex). The [shadow and entropy notes](shadows_and_entropy.md) distinguish different transitive-shadow claims and give further counting lower bounds.

## Pairwise queries are a forest-linking algorithm

After removing the resolved prefix, the revealed reachability relation is the ancestor order of a rooted forest. For $k=2$, the scheduler compares the roots of the two smallest trees, with fixed vertex ID breaking equal-size ties. The winner becomes the parent of the loser. A unique root is resolved and can be output, exposing its children as the next roots.

The queried roots are incomparable before the comparison. Adding their directed edge cannot create a cycle. Thus **no pairwise run reveals a cycle**, even if the hidden tournament is cyclic. The revealed comparisons admit a transitive completion, and the deterministic scheduler produces exactly the same transcript on that completion. A query bound proved for all transitive inputs therefore also bounds every pairwise run on an arbitrary tournament.

## A proved upper bound

Put

$$
c_0=1+\frac{\ln2}{\ln(3/2)}=2.709511291\ldots.
$$

For every hidden tournament,

$$
\boxed{
Q(n,2,m)\le n-m+(m-1)c_0\log_2 n
=n-1+(m-1)(c_0\log_2n-1).
}
$$

In particular, replacing $c_0$ by $2.71$ gives a convenient rounded upper bound.

### Charging proof

Choose a transitive completion of the pairwise transcript and mark the items of ranks $1,\ldots,m-1$. For a comparison of the two smallest root trees, let $a$ be the winner's old subtree size and $b$ the loser's. The winner's new subtree has size $a+b$.

1. **Unmarked winner.** If the winner has rank at least $m$, the loser has rank greater than $m$. Its new ancestor will not be removed before termination, so this loser cannot become a root again. There are at most $n-m$ such comparisons.
2. **Marked winner with $b\ge a/2$.** The winner's subtree grows by a factor at least $3/2$. It never loses descendants before its own output. The $m-1$ marked vertices receive at most $(m-1)\log_{3/2}n$ such charges.
3. **Marked winner with $b<a/2$.** Here $b$ is the smallest root-tree size and $a$ is the second smallest. After the link, every root tree has size at least $a>2b$. The minimum root size therefore more than doubles. There are at most $\log_2n$ such doublings between successive outputs, and at most $m-1$ output phases that can contain a marked winner.

Adding the charges proves the displayed bound. Moreover,

$$
m\ln n=m\ln m+m\ln(n/m)\le m\ln m+n/e,
$$

so $Q(n,2,m)=O(n+m\log m)$ with an absolute constant. This is the conjectured order for $k=2$.

## Exact counts for the first one or two items

### One item, arbitrary query capacity

The exact count on **every** hidden tournament is

$$
\boxed{Q(n,k,1)=\left\lceil\frac{n-1}{k-1}\right\rceil.}
$$

While there are more than $k$ residual roots, a query combines $k$ roots into one and reduces the root count by exactly $k-1$. At least two roots remain, so no vertex resolves. Once at most $k$ roots remain, the next query includes all of them and resolves its source component. This argument also applies when components merge because of revealed cycles.

### Two items, pairwise queries

The exact worst-case count is

```math
\boxed{\max_{G^*}Q(n,2,2;G^*)=n-2+\lceil\log_2 n\rceil.}
```

The initial $n-1$ comparisons combine the two smallest tree weights at every step. This is the unit-weight Huffman construction, whose binary comparison tree has maximum leaf depth $\lceil\log_2 n\rceil$. If the winner's leaf has depth $d$, it directly defeated $d$ roots. Removing the winner exposes those $d$ trees, and exactly $d-1$ further comparisons find the runner-up. To attain the upper bound, at each initial link let the root with more previous direct wins win again. Inductively, the surviving champion lies at maximum depth in the binary comparison tree. These answers are consistent with a fixed total order because the revealed graph is acyclic.

The count is optimal among all exact pairwise comparison algorithms. The classical result and its lower-bound attribution to Kislitsyn are documented in [Yao's thesis, printed pages 3–5](https://bitsavers.trailing-edge.com/pdf/mit/lcs/tr/MIT-LCS-TR-0121.pdf).

## The exact formula for general $m$ remains open

Define

$$
H(n,m)=n-m+\sum_{j=n-m+2}^{n}\lceil\log_2j\rceil,
$$

with an empty sum for $m=1$. The stronger conjecture is

```math
\boxed{\max_{G^*}Q(n,2,m;G^*)=H(n,m).}
```

This expression is a classical upper bound for **ordered top-$`m`$ tree selection**. That does not automatically prove it for BlitzRank's specified two-smallest-tree scheduler. The assertion above remains unproved in general.

For full sorting,

$$
H(n,n)=n\lceil\log_2n\rceil-2^{\lceil\log_2n\rceil}+1.
$$

This is the familiar worst-case mergesort count. The conjecture concerns the exact worst case of this scheduler, not global optimality among every comparison-sorting algorithm.

### Attribution: Kislitsyn and Hadian–Sobel solve different tasks

[Kislitsyn's 1964 paper](https://www.mathnet.ru/eng/smj5024), *On the selection of the kth element of an ordered set by pairwise comparisons*, is the source credited for the ordered-top-$`m`$ tree-selection bound. [Yao's 1974 thesis](https://dspace.mit.edu/entities/publication/442c3c68-c182-411a-8a89-39a29623c1c9), printed page 3, explicitly distinguishes two quantities:

| Task | Classical upper bound | Attribution in Yao |
|---|---|---|
| Find the first $m$ items in order | $n-m+\sum_{j=n-m+2}^{n}\lceil\log_2j\rceil$ | Kislitsyn |
| Find only the item of rank $m$ | $n-m+(m-1)\lceil\log_2(n-m+2)\rceil$ | Hadian–Sobel |

The second task does not require identifying and ordering every preceding item. Its bound should not be substituted for the ordered-output expression.

## Finite verification

The independent [pairwise verifier](../code/verify_pairwise_bounds.py) uses a heap of root trees and Python's standard library. The full verification run checks:

| Check | Verified range |
|---|---|
| Every input permutation | All $2\le n\le8$, totaling 46,232 inputs |
| Exact exhaustive worst-case curve | Equals $H(n,m)$ for every $m$ in that range |
| Larger-tree-wins adversary | Every $2\le n\le1000$ and every $1\le m\le n$ |
| Adversarial target counts | 500,499 values, all equal to $H(n,m)$ |
| Fixed-input replay | Every adversarial run is frozen into a total order and replayed; full query/response digests, output orders, and target counts agree |
| Proved bounds | The $c_0$ bound, exact top-one count, and top-two upper bound are checked on all tested inputs |

For example, the exhaustive worst-case curve at $n=8$, listed for $m=1,\ldots,8$, is

$$
(7,9,11,13,15,16,17,17).
$$

At $n=1000$, the larger-tree-wins input needs $999$ queries for top one, $1008$ for top two, and $8977$ for a full sort.

Run from the repository root:

```bash
python3 code/verify_pairwise_bounds.py --full
```

The command writes [results/pairwise.json](../results/pairwise.json). Default execution without `--full` uses exhaustive $n\le8$ and adversarial $n\le300$. The options `--exhaustive-max-n`, `--heavy-max-n`, and `--output` select other ranges and an output path. Exhaustive enumeration grows factorially.

The verifier labels the exact formula as a conjecture. Finite agreement and the construction of fixed adversarial inputs are evidence, not an all-$`n`$ proof.

## Entropy depends on the feedback model

There are two separate choices: what the algorithm must output, and what a query reveals. A small output target does not by itself reduce the alphabet of a full-ranking query.

For a strict hidden total order, the number of possible **ordered** top-$`m`$ outputs is

$$
(n)_m=\frac{n!}{(n-m)!}.
$$

A full ranking of at most $k$ queried items has at most $k!$ outcomes. Therefore every exact deterministic algorithm has worst-case depth at least

$$
\left\lceil\frac{\ln(n!/(n-m)!)}{\ln(k!)}\right\rceil.
$$

The same lower bound applies to an induced-tournament oracle by restricting its hidden inputs to transitive tournaments. This restriction is necessary: an unrestricted induced-tournament reply can have more than $k!$ possible outcomes.

Now suppose the oracle instead reports **only the ordered top $r$ within the query**, with $1\le r\le k$, leaving the remaining queried items unordered below them. Its response alphabet has at most

$$
(k)_r=\frac{k!}{(k-r)!}
$$

outcomes. In this explicitly truncated-feedback model the stronger counting bound is

$$
\boxed{
q\ge\left\lceil
\frac{\ln(n!/(n-m)!)}{\ln(k!/(k-r)!)}
\right\rceil.
}
$$

If only the unordered set of the global top $m$ is requested, replace the numerator by $\ln\binom{n}{m}$. These lower bounds are unaffected by adaptivity: a deterministic depth-$`q`$ decision tree with at most $A$ answers per query has at most $A^q$ leaves.

For the horse parameters $(n,k,m)=(25,5,3)$, full-ranking feedback gives an ordered-output counting bound of two queries. Reporting only the ordered first three within each race gives $A=5\cdot4\cdot3=60$ and raises the bound to three. For an unordered global top-three set, the latter counting bound remains two. None of these simple entropy bounds proves the seven-race minimum.

The denominator $\ln((k)_r)$ is justified when the oracle supplies only that truncated result, or when an algorithm is required to base future actions only on it. An algorithm receiving the full order may use lower placements in future query choices. Extending the truncated-feedback bound to that richer model requires a separate argument showing that the extra feedback can be discarded without affecting query complexity. The full-ranking BlitzRank upper bounds in the manuscript do not automatically apply to the truncated oracle.
