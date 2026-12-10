# Uniform query bounds and an exact finite recurrence

Christopher D. Long

Consider [Algorithm 1 and Conjecture 63](https://arxiv.org/html/2602.05448v4#A11.SS3) with the induced-tournament oracle. Let $Q$ denote the number of queries. Throughout, $2\le k\le n$ and $1\le m\le n$. Put

$$
r=n/k,\qquad L=\ln(2r),\qquad u=n/m,\qquad t=\ln(1+u).
$$

## Theorem 1. Uniform upper bounds

On **every tournament**,

```math
Q=O\left(r+\min\left\{m+\frac{mL}{k},\ \frac{rL}{t}\right\}\right).
```

On **every transitive tournament**,

$$
Q=O\left(r+\frac{mL}{k}\right).
$$

All constants are absolute. The full sorting bound is $O(r\ln(2r))$. In particular it gives $O(k\ln k)$ when $n=m=k^2$. The [square construction](square_lower.md) matches this on arbitrary tournaments. The [large-window proof](large_windows.md) matches this on transitive inputs as well.

These estimates apply to the SCC-count scheduler. The exact recurrence below assumes the least vertex ID is the representative and the component tie-breaker. The asymptotic estimates allow arbitrary tie-breaking at equal keys.

### Forest and output accounting

Orient edges from better to worse. The reachability order of the revealed strongly connected components (SCCs) is a rooted forest. Its roots have depth zero. Remove the unique root whenever there is one, continuing as long as possible. These removals give exactly the resolved prefix, since a vertex in one of several trees is incomparable with the other roots. The removed prefix contributes a common offset to the remaining predecessor counts. It precedes all unresolved vertices by original-vertex in-reach. Thus the stopping rule counts the total original weight of the prefix.

Indeed, the queried set is an ancestor ideal by depth priority. No outside node can reach into it, and the selected representatives form a tournament whose SCC condensation is totally ordered. Adding the old paths still gives a chain of blocks. First string the selected nodes into a chain in a linear extension compatible with the new blocks, then contract each block. Attach each outside child to its old parent or the block containing that parent. This describes the exact new reachability order and proves the invariant by induction. Call the intermediate chain rewrite the *virtual step*. The second scheduling key is the number of SCCs in the old subtree, less one. The [epoch paper](../paper/query_bounds.pdf) gives more detail.

Exclude the last call, which costs one. Every remaining call selects exactly $k$ nodes, as querying the whole residual forest finishes the run. Let $D$ be the maximum selected depth. At least $D$ original vertices resolve in this call. For $D>0$ all roots are queried, and the first new block with an outside child has an old parent of that child at depth at least $D-1$. Its old ancestor path is contained in the resolved prefix through this block. Without an outside child everything resolves. Hence

```math
\sum D\le m-1,\qquad \#\{D\ge1\}\le m-1.
```

Mark exactly the original vertices resolved **before** the last call. There are fewer than $m$ marks. At any prior time each SCC is monochromatic, since components cannot split. An ancestor of a marked node is marked, and in any virtual chain the marks come first. An unmarked component is never removed during the interval studied.

### Calls selecting only roots

We prove that the number of calls with $D=0$ is $O((n+mL)/k)$. Write $f=\lfloor k/2\rfloor\ge k/3$.

If fewer than $f$ selected roots are marked, more than half the selected roots are unmarked. In the forest restricted to unmarked components these were roots, and all but at most one cease to be separate roots. The number of such roots never increases, even on other calls, because an unmarked ancestor persists or merges with its descendant. This case costs at most $2n/k$ calls.

Otherwise consider the first $f$ nodes of the virtual chain, all marked. Let $s$ and $s'$ be their subtree sizes in SCC nodes before and after the virtual step, counting the nodes themselves. In particular $s'\ge k/2$. Whenever $s'\ge 3s/2$, the increase in $\ln(1+s/k)$ is at least $\ln(9/8)$. Sum this potential over currently active marked components. Virtual steps are nondecreasing. Collapsing $d$ excess nodes removes at most $d$ terms, and the decrease at surviving nodes costs at most $d$ in total. Indeed, at most $k$ nodes have changed subtrees, each shrinks by at most $d$, and the derivative is at most $1/k$. Removed terms, including those lost upon output, together cost at most $mL$, as each can be charged to a distinct original marked vertex. The final potential can be charged the same way to surviving marks. Since $\sum d\le n$, the total count of these increases is $O(n+mL)$.

For a remaining position $i$ we have

$$
s_i>2\sum_{j>i}s_j,
$$

because the old root subtrees are disjoint and the new size is the suffix sum. If $b$ such positions occur, their old sizes decrease by factors greater than two. The last of them exceeds twice the larger of $k/2$ and the minimum old root size, since at least $k/2$ roots follow. The $k$ smallest roots were selected, so the minimum root size after the virtual step is at least the maximum selected size. Consequently

```math
\mu=\ln\max\{k/2,\ \text{minimum root size}\}
```

increases by at least $b\ln 2$. When $b=0$ it still cannot decrease in the virtual step. Contractions cost at most $2d/k$ in this potential. The range has length at most $L$. Between successive output events all calls select only roots, except possibly the call ending the interval. If the latter also selects only roots, measure its increase before removing the output. There are at most $m$ such intervals. This bounds the sum of $b$ by $O(mL+n/k)$. Dividing the total charge by $f$ proves the root estimate.

### Calls reaching a positive depth

For an active SCC $v$ write $W(v)$ for its subtree size in **original vertices**, and $W'(v)$ for its virtual size. Every original vertex keeps all its old descendants through virtual steps and contractions. A surviving vertex never loses descendants to prefix removal.

Fix $A\ge2$. For each of the first $f$ positions, $W'\ge k/2$. Call a position large if $W'\ge A W$. At a large position the potential per original vertex

```math
\phi(W)=\ln\max\{1,2AW/k\}
```

increases by at least $\ln A$. Indeed the new size is at least $`A\max\{W,k/(2A)\}`$. Freeze terms upon output. The total number of large positions is at most $n\ln(2Ar)/\ln A$.

Every other position has $W>k/(2A)$. Group its old size into dyadic intervals $[x,2x)$ starting at $k/(2A)$. At a fixed old depth in one such bin the old subtrees are disjoint. The first of these nodes in the virtual chain acquires a subtree containing all those subtrees, but of mass less than $2Ax$. There are therefore fewer than $2A$ such positions per depth and bin. This is the key packing estimate.

There are at most $1+\log_2(2Ar)$ bins. Over calls with $D\ge1$, the sum of $D+1$ is at most $2(m-1)$. If $q_+$ is their number, then

$$
f q_+\le \frac{n\ln(2Ar)}{\ln A}
       +4A(m-1)(1+\log_2(2Ar)).
$$

Take $A=2\sqrt u$. We have $\ln A\asymp t$, $\ln(2Ar)=O(L+t)$, and $t\le2\sqrt u$. Thus $q_+=O(r(1+L/t))$. We also have $q_+\le m-1$. Combine with the root estimate and $t\le u$ to obtain the first bound.

### Transitive refinement

When there are no contractions, the number of unmarked ancestors of an unmarked vertex cannot decrease before the last call. Calls with $D\ge k/4$ cost at most $4m/k$. For the remaining positive-depth calls with fewer than $f$ marks, the unmarked suffix has length at least $k-f+1$. All but its first $\lceil k/4\rceil$ vertices acquire at least $k/4$ unmarked ancestors. At least $k/4$ vertices are thereby excluded from every later call of depth less than $k/4$. This costs at most $4n/k$ calls.

In each other positive-depth call the first $f$ positions are marked. Use the preceding packing estimate with $A=2$, summing the gain potential only over the fewer than $m$ marked vertices. The result is $O(mL/k)$ calls. This proves the transitive estimate. Merging several unmarked ancestors into one can invalidate the exclusion argument on cyclic inputs.

### Sharp regimes and limits

The top-one count is always $\lceil(n-1)/(k-1)\rceil$. Thus the all-tournament estimate is sharp up to constants, for example, if $m\le nL^{-1}$ and $m\le n/k$, or if $m\le n/\sqrt r$. In the latter case $t\ge\ln(1+\sqrt r)$ suffices. For transitive inputs the $\Theta(n/k)$ regime includes every $m\le n/L$. For bounded $k$ the usual ordered-output counting lower bound together with top one also gives the matching order. Two companion arguments give additional matching results.

* The [square construction](square_lower.md) gives $\Theta(k\ln k)$ for $n=m=k^2$ on arbitrary tournaments. In particular
  $`\max\{Q(n,k,m): n/k\le R\}=\Theta(R\ln(2R))`$ for $R\ge 2$, with the maximum also taken over all inputs. The upper estimate follows from Theorem 1 and the lower estimate uses $k=\lfloor R\rfloor$. Thus the logarithm is necessary in any uniform bound expressed only in terms of $n/k$.
* The [smooth potential](smooth_energy.md) gives $\Theta((n+mL)/k)$ for both classes, simultaneously for all targets, when $\ln n\ge Ck\ln(2k)$ for a sufficiently large absolute constant $C$. The [squared-log potential](large_n_lower.md) gives a separate proof under a stronger size condition.

The [large-window proof](large_windows.md) achieves the square lower bound on total orders and covers every target when $\lfloor n/k\rfloor\le k$. Combined with Theorem 1 this determines the [least fixed-capacity constant](conjecture_63.md#how-large-must-the-fixed-capacity-constant-be) on total orders up to absolute factors. The [three-parameter research proof](transitive_characterization.md) treats the remaining transitive triples. A gap remains for some partial targets on arbitrary tournaments.

## Theorem 2. An exact, finite worst-case recurrence

Store the residual forest, the original sizes of its components, their representative ID order, and an undirected bit for each pair of active representatives that have been **directly queried together**. Reachability alone cannot be used to declare an edge already queried. The bit needs no orientation, since between distinct components every previously queried edge agrees with the forest.

Normalize by removing resolved roots. Let $F(S,j)$ be the maximum number of further calls needed for $j$ additional original outputs from this normalized state. Set $F(S,j)=0$ for $j\le0$. Otherwise select the scheduler's ideal and range over all ordered partitions $P$ of it that satisfy the following tests.

1. Every old ancestor is in the same or an earlier block than each selected descendant.
2. Singletons are allowed. A block of two old components is allowed precisely when one already reaches the other and their current representatives have never been queried together.
3. In a block of size at least three, take any old linear extension of the block. Every nonempty proper prefix must have a directly untested pair crossing to its complement within that block.

Write $S_P$ for the new normalized forest after this rewrite, and $w_P$ for the original weight just removed. Record that all surviving queried representatives have been directly compared to each other. Discard all bits incident to representatives that cease to be active, and retain the others. Then

$$
F(S,j)=1+\max_P F(S_P,j-w_P).
$$

The initial state consists of $n$ isolated unit vertices and no tests. Restrict to singleton blocks to get the exact transitive worst case. A state with at least two roots and at most $k$ nodes has value one for every positive feasible target.

**Why the block test is exact.** For two old components, the one new edge cannot supply both directions. If a forward path already exists and the representative pair is free, orient it backwards. This merges the two components even though a tournament on two vertices cannot have a cycle. The ordered partition test forces any intermediate components of an old path to belong to the same block.

For a block of at least three components, include all allowed directions of direct edges on the block. Previously tested pairs have only their old direction, and free pairs initially have both. All forward directions along the chosen extension are present. Consequently the allowed digraph is strongly connected exactly when every proper prefix admits a backward arc. Old paths impose no extra obstruction. The ideal contains every intermediate old SCC on such a path, and if the endpoints lie in the same block all intermediates do too. Old paths run forward in the extension.

In a strongly connected allowed digraph of this form one can orient the free pairs one at a time while retaining strong connectivity. Given a free pair $x,y$, delete **both** arcs of this pair temporarily. If there is no directed detour in either direction, the set reachable from $x$ and the set reachable from $y$ in the remaining digraph are disjoint. Indeed, a common reachable vertex has a path in the original digraph to the first of $x,y$ that it encounters, giving a detour. Strong connectivity implies that these two reachable sets cover the block, by considering the last visit to $x$ or $y$ on a path. No other arc can join the two sets by reachability. This would make $xy$ a bridge in the undirected complete graph, which is impossible for a block of size at least three. Thus a detour exists and one orientation can be discarded. Iterate. Cross-block pairs can all be oriented forward, which respects every previously tested edge.

The least-ID representative of a merged block is one of the current representatives. A retired representative can never become active again. Hence every subsequent answer allowed by the recurrence extends the same partial orientation of original pairs. Completing all still-free edges arbitrarily gives one fixed tournament realizing that branch of the recurrence. Conversely every fixed tournament follows an allowed branch. Each call compares two previously incomparable roots, so recursion terminates. The transitive specialization has a fixed realization by completing the final partial order linearly.

[Reference implementation](../code/exact_forest.py) computes all targets at once by coordinatewise maximization. It enumerates at most $k!2^{k-1}$ ordered partitions per state before feasibility tests. The running time is exponential. The recurrence gives exact values for finite parameters and serves a different purpose from a matching asymptotic estimate.

```bash
python3 code/exact_forest.py --check
python3 code/exact_forest.py 8 3
python3 code/exact_forest.py 8 3 --transitive
```

For $n=8,k=3$, both worst-case curves, indexed by $m=1,\ldots,8$, are $(4,5,6,7,8,9,9,9)$. The independent test compares both models to direct enumeration of all tournaments and permutations for every $n=2,\dots,6$, $k=2,\dots,n$, and $m=1,\dots,n$ (140 coordinate checks).


### Regression for a change of representative

For $n=10,k=4$, take the tournament with outgoing bit masks
$(1006,1020,888,928,1001,192,904,260,544,160)$ on vertices numbered from zero. In call three we learn $8\to 9$. In call four, $5,6,8$ merge with representative 5. In call five, the query on $1,5,7,9$ reveals $9\to5$ and the middle block consists of the two old components represented by 5 and 9. They merge via the old path through 8. The [regression test](../code/exact_forest.py) replays the fixed tournament by explicit reachability and checks that the recurrence accepts this outcome.
