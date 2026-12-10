# Shadow comparisons and information lower bounds

These results concern the deterministic scheduler in Conjecture 63 of
[BlitzRank, arXiv:2602.05448v4](https://arxiv.org/html/2602.05448v4), with the
full induced-tournament oracle and fixed vertex-ID ties. An edge points from
the preferred vertex to the other vertex. The entropy argument also applies
to a ranking oracle that returns the true restriction on transitive inputs.

## A five-item counterexample to arbitrary-shadow domination

Let `n = 5`, `k = 3`, and `m = 3`. Give the hidden tournament these edges:

| Vertex | Vertices it beats |
|---|---|
| 0 | 4 |
| 1 | 0, 2, 3 |
| 2 | 0 |
| 3 | 0, 2 |
| 4 | 1, 2, 3 |

The directed cycle `0 -> 4 -> 1 -> 3 -> 2 -> 0` visits every vertex, so the
hidden tournament is strongly connected. Its SCC tier structure has only
one tier. Therefore every total order of its five vertices is a compatible
transitive shadow.

The exact scheduler uses these three queries:

| Query | Selected vertices, in scheduling order | Oracle's order |
|---|---|---|
| 1 | 0, 1, 2 | 1 > 2 > 0 |
| 2 | 3, 4, 1 | 4 > 1 > 3 |
| 3 | 3, 2, 0 | 3 > 2 > 0 |

The shadow `3 > 4 > 0 > 1 > 2` instead uses two queries, with responses
`0 > 1 > 2` and `3 > 4 > 0`. Hence the cyclic input takes more queries than
this particular compatible shadow.

The other shadow `4 > 1 > 3 > 2 > 0` reproduces the original three-query
transcript exactly. In fact the original run never reveals a cycle, even
though the hidden tournament is strongly connected.

This distinguishes three statements:

1. **Domination by every compatible shadow:** for every hidden tournament
   `G` and every SCC-respecting transitive shadow `T`, `Q(G) <= Q(T)`.
   The example refutes this statement.
2. **Existence of a dominating compatible shadow:** for every `G`, there
   exists such a `T` with `Q(G) <= Q(T)`. The example does not refute this.
3. **Transitive tournaments attain the overall worst case:** the maximum
   over all hidden tournaments equals the maximum over transitive hidden
   tournaments. The example does not refute this statement either.

Remark 67 gives an informal shadow argument and explicitly leaves its formal
reduction open. The example defeats the arbitrary-choice step in that
argument; it does not resolve the weaker worst-case conjecture.

### Runs that reveal no cycle

For the full induced-tournament oracle, any cycle-free run admits a
transcript-matching transitive shadow. Within each SCC of the *hidden*
tournament, topologically sort the revealed edges, then concatenate these
orders in the hidden SCC tier order. This construction is possible because
the revealed graph is acyclic and all inter-tier edges point forward.

Every revealed comparison agrees with the resulting total order. Induction
on the query number shows that the deterministic scheduler selects the same
query and receives the same response at each step. Thus the shadow has
exactly the same query count, not merely a larger one.

## Ordered and unordered output counting

An **ordered** top-`m` output has

$$
(n)_m = \frac{n!}{(n-m)!}
$$

possible values. Restrict attention to transitive hidden tournaments. A
query of at most `k` items has at most `k!` possible outcomes, for both the
full pairwise oracle and a truthful ranking oracle. A deterministic
decision tree with worst-case depth `q` consequently has at most `(k!)^q`
leaves. Distinct ordered outputs require distinct leaves, so

$$
q \ge
\left\lceil
\frac{\ln(n!/(n-m)!)}{\ln(k!)}
\right\rceil.
$$

This strengthens the `ln(m!)/ln(k!)` counting argument in Remark 65: the
algorithm must identify which items occupy the first `m` positions as well
as their order. It is a worst-case lower bound for every exact deterministic
algorithm, not a claim that the bound is achievable.

If the requested answer is only the **unordered set** of the top `m`, the
same output-counting proof instead gives

$$
q \ge
\left\lceil
\frac{\ln\binom{n}{m}}{\ln(k!)}
\right\rceil.
$$

For example, the ordered bound at `(n,k,m)=(5,3,3)` is `3`, whereas the
unordered bound is `2`. These are worst-case statements; they do not forbid
the two-query easy shadow above. At `(25,5,3)`, both counting bounds give
only `2`, illustrating that this information argument alone does not capture
the structural difficulty of the horse puzzle.

## Raw conjectural scale and experimental reference curve

Use distinct symbols for the conjectured expression

$$
\mathcal B(n,k,m)
=\frac{n-1}{k-1}
+\frac{m-1}{k-1}\log_k m
$$

and the larger experimental reference curve in equation (16):

$$
E(n,k,m)
=\left\lceil\frac{n-1}{k-1}\right\rceil
+\frac{m-1}{k-1}(1+\log_k m).
$$

The paper denotes the latter curve by `B` in its empirical section. A
numerical ratio should always identify which denominator it uses.

The paper reports the factor `1.25` for its tested sample. Examples outside
that sample can rule out a universal extension of that envelope without
contradicting the reported finite experiment. Exceeding a fixed numerical
factor also does not refute the conjecture's unspecified big-O constant.

## A necessary uniform multiplicative constant

In this section, $Q(n,k,n)$ denotes the worst-case query count over transitive inputs (and the same obstruction applies to the worst case over all inputs). For full sorting (`m = n`) and each fixed `k`, Stirling's formula gives

$$
\ln(n!) = n\ln n-n+O(\ln n),
\qquad
E(n,k,n) \sim \mathcal B(n,k,n)
\sim \frac{n\ln n}{(k-1)\ln k}.
$$

The information lower bound therefore implies

$$
\liminf_{n\to\infty}\frac{Q(n,k,n)}{E(n,k,n)}
\ge R_k:=\frac{(k-1)\ln k}{\ln(k!)}.
$$

The same inequality holds with `mathcal B` as denominator. In particular,
`R_k > 1` for every `k >= 3`, since `k! < k^(k-1)` in that range. Thus no
algorithm can satisfy `Q <= E` for all sufficiently large `n` at any fixed
`k >= 3`.

Taking just `k = 9` yields

$$
\boxed{
C \ge R_9
=\frac{8\ln9}{\ln(9!)}
=1.3730693251\ldots
}
$$

for any uniform multiplicative bound `Q <= C E`, or `Q <= C mathcal B`.
The same necessary constant applies if the claimed bound has a lower-order
additive term for fixed `k`. In particular a universal factor `1.25` is
information-theoretically impossible, independently of the scheduler.

The strict inequality `R_9 > 5/4` has the exact integer certificate

$$
9^{32} > (9!)^5.
$$

This counting argument alone is compatible with a larger uniform constant for other algorithms. The [scheduler-specific counterexample](../paper/uniform_counterexample.pdf) rules out every uniform constant for BlitzRank. The counting argument does not assert that `R_9` is an achievable constant, nor that it is the largest
obstruction supplied by more refined lower-bound methods.

## Reproducibility

From the repository root, run:

```bash
python3 code/verify_shadow_entropy.py
```

The script writes `results/shadow_entropy.json`. An
optional `--output PATH` changes that destination. It checks the full three
query traces, verifies that both total orders preserve the hidden SCC
tiers, computes the finite information bounds using exact integer powers,
and checks the exact inequality `9^32 > (9!)^5`. The decimal value of `R_9`
is only a display approximation; the strict factor-`1.25` obstruction uses
integer arithmetic. The asymptotic conclusion follows from the proof above,
not from extrapolating those finite checks.
