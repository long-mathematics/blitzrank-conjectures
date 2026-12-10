# BlitzRank conjectures

**Conjecture 63 fails with a constant uniform in $n,k,m$.** A fixed total order can force BlitzRank† to use asymptotically more queries than the proposed bound. The bound holds on every tournament when either the query capacity $k$ or the target size $m$ is fixed.

[Result and proof guide](docs/conjecture_63.md) · [Counterexample PDF](paper/uniform_counterexample.pdf) · [Epoch bounds PDF](paper/query_bounds.pdf) · [Three-parameter proof](docs/transitive_characterization.md) · [Verification](docs/verification.md)

## The counterexample

[Agrawal, Nguyen and Kiela, Appendix K.3](https://arxiv.org/html/2602.05448v4#A11.SS3) ask whether the worst-case query count of their deterministic scheduler is $O(\mathcal B)$, where

$$
\mathcal B(n,k,m)=\frac{n-1}{k-1}+\frac{m-1}{k-1}\log_k m.
$$

There are $n$ items, one query compares up to $k$ items, and the goal is an ordered prefix of length $m$. On a total order each query returns the complete ranking of its items.

Take **$n=m=k^2$**. The proposed scale is $3(k+1)$. [Corollary 2 of the counterexample manuscript](paper/uniform_counterexample.pdf) constructs a permutation $\pi$ for each $k$ with

$$
\frac{Q_\pi(k^2,k,k^2)}{\mathcal B(k^2,k,k^2)}
\ \ge\ \frac{k}{12(k+1)}\sqrt{\ln(k/2)}
\ \longrightarrow\ \infty.
$$

This disproves the uniform statement over all tournaments because total orders are a subclass. The same permutation works for every stopping target in the manuscript's lower bound. In particular, the separation persists at $m=\lfloor k^2/(\ln k)^{1/4}\rfloor$, where $m/n\to0$.

The disproof is self-contained. It uses neither the sharper asymptotic characterization below nor a computational extrapolation.

## What changes when a parameter is fixed?

| Scope | Result | Proof |
|---|---|---|
| All tournaments, fixed $k$ | $Q=O_k(\mathcal B)$ uniformly over $n,m$ | [Theorem 4](paper/query_bounds.pdf) |
| All tournaments, fixed $m$ | $Q=\Theta_m(n/k)$ uniformly over $n,k$ | [Corollaries 6 and 8](paper/query_bounds.pdf) |
| Total orders, fixed $k$ | The least constant in $Q\le C_k\mathcal B$ grows as $\Theta(\ln k)$ | [Cost of uniformity](docs/conjecture_63.md) |
| $n=m=k^2$ | $\Theta(k\ln k)$ on total orders and on arbitrary tournaments in the worst case | [Large windows](docs/large_windows.md) and [uniform upper bound](docs/uniform_bounds.md) |

Thus even the result for fixed $k$ has a sharp dependence on $k$ for total orders. The square family already forces the logarithmic factor.

## The three-parameter characterization

Let $Q_{\rm tr}$ denote the maximum over total orders for each triple $2\le k\le n$, $1\le m\le n$. The [research proof](docs/transitive_characterization.md) gives

```math
\boxed{Q_{\rm tr}(n,k,m)=\Theta\!\left(\frac{n+m\ln(2n/k)}{k}\right).}
```

The constants are absolute. The maximizing permutation may depend on $m$. The two terms balance at $m=n/\ln(2n/k)$. Below this threshold the first output already costs the right order. Above it, the cost of extending the ordered prefix determines the bound.

**Verification status.** The full characterization is pending independent verification. The [large-window proof](docs/large_windows.md) covers $\lfloor n/k\rfloor\le k$ separately, and a [smooth potential](docs/smooth_energy.md) covers $\ln n\ge Ck\ln(2k)$ for sufficiently large $C$. The intermediate range uses a longer construction. It assembles a forest that repeatedly returns to the same shape after advancing a small part of the output. The tests check the rotations from prepared forests. They do not simulate the entire preparation from isolated vertices.

### Open problem for arbitrary tournaments

Write $r=n/k$, $L=\ln(2r)$ and $t=\ln(1+n/m)$. The [uniform upper bound](docs/uniform_bounds.md) gives

```math
Q_{\rm all}=O\!\left(r+\min\left\{m+\frac{mL}{k},\frac{rL}{t}\right\}\right).
```

Since $Q_{\rm all}\ge Q_{\rm tr}$, the transitive characterization supplies the lower bound $\Omega(r+mL/k)$. These estimates match for full sorting. **Does $Q_{\rm all}=O(r+mL/k)$ hold for every partial target?** Exact equality of the two worst-case counts at each triple is a separate, stronger question.

## Scope and related results

The [model](docs/model.md) specifies the scheduler, its tie rules and the oracle. The paper orders unresolved strongly connected components by their numbers of predecessor components and then descendant components. The [released implementation](https://github.com/ContextualAI/BlitzRank/tree/076018cf6153608203029e29562c36f50273b348/blitzrank/engine/algorithms/tournament_graph) counts original vertices, which can change the ordering on cyclic inputs. The bounds here concern the paper's scheduler. Truncated feedback, such as seeing only the first three finishers in each race, changes the query model.

| Topic | Result |
|---|---|
| [Epochs and output events](paper/query_bounds.tex) | An epoch starting with $\rho$ unresolved roots takes $\lceil(\rho-1)/(k-1)\rceil$ calls. Top one takes exactly $\lceil(n-1)/(k-1)\rceil$. |
| [Pairwise queries](docs/selection_bounds.md) | Every transcript has a transitive completion. The exact top-two worst case is $n-2+\lceil\log_2 n\rceil$. The general Kislitsyn formula remains open for this scheduler. |
| [Exact finite recurrence](docs/uniform_bounds.md) | The solver remembers directly tested pairs. A ten-item regression covers a merger of two old components through an untested representative edge. |
| [Shadows and information bounds](docs/shadows_and_entropy.md) | A five-item example refutes domination by every compatible transitive shadow. The ordered-output counting bound rules out a universal factor of $1.25$ against the empirical curve. |
| [Independent square construction](docs/square_lower.md) | A second proof of the square lower bound uses cyclic contractions. |

## Reproduce the results

Run from the repository root with Python 3.10 or later and the standard library.

~~~bash
make verify
~~~

The [verification guide](docs/verification.md) lists the individual commands and limits of each test. The suite includes 140 exact worst-case coordinates through $n=6$, 59,115 stopping targets on 276 permutations, five fixed-input certificates and 40,308 queries across two transitive rotation constructions.

For example, the [800-item certificate](data/certificates/heavy_first_n800_k10.json) gives 566 queries at $k=10$ for full sorting. Two independent engines agree on every query and response. This exceeds the paper's experimental reference envelope of about 544.4 for that triple. The proof of unbounded growth uses the separate [path construction](code/verify_density.py).

For a quick check, run the [finite solver](code/exact_forest.py) in both models.

~~~bash
python3 code/exact_forest.py 8 3
python3 code/exact_forest.py 8 3 --transitive
~~~

Both return $(4,5,6,7,8,9,9,9)$, indexed by $m=1,\ldots,8$. Each coordinate is a separate maximum.

The [manuscripts](paper/) include editable LaTeX sources. Rebuild them with Tectonic using the command below.

~~~bash
make paper
~~~

[Proof notes](docs/) · [Code](code/) · [Fixed inputs](data/) · [Recorded results](results/) · [Citation metadata](CITATION.cff)

## Reference

Sheshansh Agrawal, Thien Hang Nguyen and Douwe Kiela, [*BlitzRank: Principled Zero-shot Ranking Agents with Tournament Graphs*](https://arxiv.org/abs/2602.05448v4), arXiv:2602.05448v4 (2026), Algorithm 1 and Appendix K. The [proof guide](docs/conjecture_63.md) distinguishes the earlier transitive formulation in versions 1 and 2.

## License

[MIT](LICENSE). Copyright © 2026 Christopher D. Long.
