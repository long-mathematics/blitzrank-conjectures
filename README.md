# BlitzRank conjectures

For a fixed underlying ranking, the [three-parameter proof](docs/transitive_characterization.md) gives the worst-case order of the BlitzRank† scheduler as

$$
Q_{\rm tr}(n,k,m)=\Theta\!\left(\frac{n+m\ln(2n/k)}{k}\right).
$$

This is a research proof pending independent verification. The constants are uniform in all three parameters. The input can depend on the requested prefix length. The case $n=m=k^2$ alone gives $\Theta(k\ln k)$, while Conjecture 63 proposes the scale $3(k+1)$. The [shorter square argument](docs/large_windows.md) works for all targets whenever $\lfloor n/k\rfloor\le k$. The earlier [counterexample](paper/uniform_counterexample.pdf) gives one order for all targets and has a simpler construction.

Write $r=n/k$, $L=\ln(2r)$ and $t=\ln(1+n/m)$. The corresponding bounds for the full-ranking or induced-tournament model are

| Input class | Worst-case queries |
|---|---|
| Transitive tournaments | $\Theta(r+mL/k)$ |
| Arbitrary tournaments | Between $\Omega(r+mL/k)$ and $O(r+\min\{m+mL/k,\ rL/t\})$ |

The exact order for arbitrary tournaments remains open in the gap between those bounds. The envelope depending only on $r$ is $\Theta(r\ln(2r))$ in both classes. The finite recurrence computes target-specific maxima for small triples. Its two-component transition was corrected after finding a ten-item witness.

[Three-parameter proof](docs/transitive_characterization.md) · [Uniform upper bounds and corrected recurrence](docs/uniform_bounds.md) · [Large windows](docs/large_windows.md) · [Large inputs](docs/smooth_energy.md) · [Model](docs/model.md) · [Verification and audit](docs/verification.md)

The computational checks include small exact instances, explicit counterexamples and the repeated rotations. They do not implement the full asymptotic initialization or independently certify the mathematical proof.

## Problem and status

Assume $n\ge2$, $2\le k\le n$, and $1\le m\le n$. A query reveals the induced tournament on at most $k$ selected items. In nontransitive inputs, the target order respects the strongly connected component (SCC) tiers; items in the same hidden SCC are tied. The scheduler orders unresolved SCCs by their numbers of predecessor SCCs, then descendant SCCs, with fixed ID ties, and queries one representative per selected SCC.

Conjecture 63 in [Agrawal, Nguyen and Kiela](https://arxiv.org/html/2602.05448v4#A11.SS3) proposes the scale

$$
\mathcal B(n,k,m)=\frac{n-1}{k-1}+\frac{m-1}{k-1}\log_k m.
$$

| Question | Status |
|---|---|
| Conjecture 63 for each fixed $k$, on all tournaments | Proved; the implied constant may depend on $k$ |
| Conjecture 63 for each fixed $m$, uniformly over $k$ | Proved: $Q=O_m(n/k)$ |
| One constant valid for all $n,k,m$ | **False**, even for transitive tournaments and even along some sequences with $m=o(n)$ |
| Sharp uniform bound in $r=n/k$ alone | $\Theta(r\ln(2r))$ as a worst-case envelope over all tournaments |
| Square diagonal, all tournaments | $\Theta(k\ln k)$ |
| Square diagonal, transitive inputs | $\Theta(k\ln k)$ by the [large-window construction](docs/large_windows.md) |
| All targets when $\ln n\ge C k\ln(2k)$ for sufficiently large $C$ | $\Theta((n+m\ln n)/k)$ in both models |
| Exact top-one count on every tournament | Proved: $\lceil(n-1)/(k-1)\rceil$ |
| Pairwise queries, arbitrary tournaments | Proved explicit bound below; every transcript has a transitive completion |
| Exact pairwise worst-case count for $m\le2$ | Proved and optimal |
| Exact pairwise Kislitsyn formula for all $m$ | Open; exhaustive verification through $n=8$ |
| Every compatible transitive shadow dominates its cyclic input | False; explicit five-item counterexample |
| Some transitive input always attains the overall worst case | Open for $k\ge3$ |
| Universal factor $1.25$ relative to the empirical reference curve | Impossible by information counting; explicit scheduler certificates also exceed it |

The proofs concern the paper's SCC-count scheduler. The released implementation uses a different reach-count convention on cyclic inputs; [model.md](docs/model.md) describes that distinction.

## A simpler simultaneous counterexample

For $n=rk$ with $r,k\ge2$, a single total order $\pi$ works for every stopping target $m$. With $\ln_+ x=\max(0,\ln x)$, [Theorem 1](paper/uniform_counterexample.pdf) gives

$$
Q_\pi(n,k,m)\ge \frac{1}{2k}\sum_{i=1}^m
\sqrt{\ln_+\!\left(\frac{n-i+1}{k}\right)}.
$$

For arbitrary $n$, the construction gives the lower bound

$$
Q_\pi(n,k,m)=\Omega\!\left(\frac nk+\frac mk\sqrt{\ln(n/k)}\right).
$$

For example, take $n=k^2$ and $m=\lfloor n/(\ln k)^{1/4}\rfloor$. The requested fraction tends to zero, but the construction still needs $\Omega(k(\ln k)^{1/4})$ queries against a proposed $O(k)$ bound.

The adversary starts with disjoint sorted lists. For each later query it forms paths in the revealed forest, prioritizing the ratio of the full subtree size to the number of queried vertices in that subtree. This limits each vertex's increase in known successors. A branch left at the end of a path constrains how much farther the next query can reach below the same vertex. Summing those constraints over the run gives the lower bound.

Each answer preserves every comparison already made. The final permutation reproduces the entire run, including every earlier stopping time. The construction uses only truthful rankings of the queried sets. The lower bound concerns the scheduler specified in the conjecture.

[Verification code](code/verify_density.py) · [Recorded results](results/density.json) · [Fixed permutations](data/density/)

## Upper bounds and the forest structure

The [uniform proof](docs/uniform_bounds.md) counts selected vertices by depth and subtree size. At a given depth the old subtrees are disjoint. Within each size range only a few can enter the new chain without a large gain in subtree size. Large gains are bounded by a logarithmic potential. The [square lower bound](docs/square_lower.md) constructs a forest with about $\log_2 k$ visible trees that reproduces its shape after each query.

For comparison, the [epoch manuscript](paper/query_bounds.pdf) and its [source](paper/query_bounds.tex) give the following estimate on arbitrary tournaments, with an absolute implied constant.

$$
Q=O\!\left(\frac{n[1+\log\min\{k,m\}]+m\log m}{k}+m\right).
$$

The revealed reachability order on SCCs is always a rooted forest. Each query selects an ancestor-closed set, replaces it by a chain of SCC blocks, and contracts those blocks. Resolved items form an initial trunk. An epoch beginning with $\rho$ unresolved roots takes exactly

$$
\left\lceil\frac{\rho-1}{k-1}\right\rceil
$$

queries before the next output event. Combining this identity with a potential for marked components gives the main bound.

Set $c_0=1+\ln2/\ln(3/2)=2.709511291\ldots$. On transitive inputs, for $k\ge3$,

$$
Q\le \left\lceil\frac{n-1}{k-1}\right\rceil
+(m-1)\left(2+\frac{c_0\log_2 n-2}{k-1}\right).
$$

For pairwise queries, on every hidden tournament,

$$
Q\le n-1+(m-1)(c_0\log_2 n-1).
$$

The exact pairwise top-two worst case is $n-2+\lceil\log_2 n\rceil$. The proposed exact formula for general $m$ is

$$
H(n,m)=n-m+\sum_{j=n-m+2}^{n}\lceil\log_2 j\rceil.
$$

This is the classical Kislitsyn ordered-selection count. Its equality with this scheduler's worst case remains unproved; it is not a claim of optimality among all sorting algorithms. See [pairwise selection bounds](docs/selection_bounds.md).

A complementary theorem, useful for large queries, is

$$
Q\le1+\left\lfloor\frac{\binom n2+k(m-1)}{\binom k2}\right\rfloor.
$$

The [exact solver](code/exact_forest.py) enumerates feasible ordered partitions of a query and remembers direct comparisons between surviving representatives. For example, at $n=8,k=3$ both the general and transitive worst-case counts by target size are $(4,5,6,7,8,9,9,9)$.

## Information lower bounds and counterexamples

Any exact deterministic algorithm that identifies the **ordered** top $m$ needs, in the worst case,

$$
Q\ge\left\lceil\frac{\ln(n!/(n-m)!)}{\ln(k!)}\right\rceil.
$$

The proof restricts to transitive inputs, so it applies to both the full tournament oracle and a truthful ranking oracle. An unordered target instead has $\binom nm$ possible outputs. If each query itself reveals only its local top $r$, its answer alphabet changes to $k!/(k-r)!$; that is a distinct feedback model, discussed in [selection_bounds.md](docs/selection_bounds.md).

For full sorting, this lower bound forces any universal multiplicative constant relative to $\mathcal B$ to satisfy

$$
C\ge\frac{8\ln9}{\ln(9!)}=1.3730693251\ldots.
$$

The paper's empirical reference curve is the larger expression

$$
E(n,k,m)=\left\lceil\frac{n-1}{k-1}\right\rceil
+\frac{m-1}{k-1}(1+\log_k m).
$$

The same necessary constant applies to $E$. A universal factor $1.25$ is therefore impossible, although the paper's statement about its particular experimental sample is unaffected.

The fixed-input certificate at $(n,k,m)=(4096,64,4096)$ gives $Q=331$, while $E=260$ and $1.25E=325$. A smaller certificate at $(800,10,800)$ gives $Q=566>1.25E\approx544.385$. Independent reachability and forest engines replay every query and response in all five supplied rank-permutation certificates.

An explicit five-item tournament also takes three queries while one compatible transitive shadow takes two. Another compatible shadow reproduces all three queries. This refutes **arbitrary-shadow domination**, without resolving existence of a dominating shadow or transitive attainment of the worst case. The complete example and proofs are in [shadows_and_entropy.md](docs/shadows_and_entropy.md).

The [larger compressed simulations](results/empirical_counts.json) use a different adversary. The divergence proof uses the path construction above.

## Reproduce the results

The verification scripts require Python 3.10 or later and use only the standard library. Run the following command from the repository root.

```bash
make verify
```

The exact recurrence and both rotation checks print their counts. The other six checks write reports in `results/`.

| Check | Scope |
|---|---|
| Exact recurrence | 140 coordinatewise maxima against independent exhaustive enumeration through $n=6$ in both models |
| Square rotation | 4,536 transitions in 54 tests and 11,580 intervals of supply widths at 12 large capacities |
| Transitive rotations | 27,204 queries in 180 remainder cases and 13,104 in 12 two-level cases |
| Uniform counterexample | All 59,115 targets on 276 inputs, including independent full replay on 272 inputs |
| Fixed transitive certificates | Five inputs, up to $n=4096$; complete query/response agreement between independent engines |
| Complementary depth bound | 33,416 inputs and 96,633 nonfinal full queries |
| Epoch bound | All 1,024 tournaments on five vertices, across nine $(k,m)$ choices: 9,216 runs and 21,184 local transitions |
| Pairwise formula | All 46,232 permutations for $2\le n\le8$; 999 heavy-first inputs through $n=1000$, covering 500,499 targets |
| Shadows and entropy | Three exact transcripts, SCC compatibility, integer output counting, and $9^{32}>(9!)^5$ |

The finite checks support the implementations and certificates. The [uniform proof](docs/uniform_bounds.md) contains the arguments for the general upper bounds. [verification.md](docs/verification.md) gives individual commands, output paths, and the different verification levels used for larger simulations.

The following target rebuilds the two PDF manuscripts with [Tectonic](https://tectonic-typesetting.github.io/).

```bash
make paper
```

## Repository contents

| Path | Contents |
|---|---|
| [`paper/`](paper/) | Counterexample and upper bounds, with both PDFs and LaTeX sources |
| [`docs/`](docs/) | Uniform estimates, matching regimes, exact recurrence, model, and reproduction guide |
| [`code/`](code/) | Independent reachability/forest simulators and certificate verifiers |
| [`data/density/`](data/density/) | Static permutations generated by the path construction |
| [`data/certificates/`](data/certificates/) | Fixed transitive permutations for direct replay |
| [`results/`](results/) | Verification reports and explicitly qualified computational counts |

## References

- S. Agrawal, T. H. Nguyen, and D. Kiela, [*BlitzRank: Principled Zero-shot Ranking Agents with Tournament Graphs*](https://arxiv.org/html/2602.05448v4), Algorithm 1 and Appendix K.
- [Authors' reference implementation](https://github.com/ContextualAI/BlitzRank/tree/076018cf6153608203029e29562c36f50273b348/blitzrank/engine/algorithms/tournament_graph), pinned for the model comparison.
- S. S. Kislitsyn, [*On the selection of the k-th element of an ordered set by pairwise comparisons*](https://www.mathnet.ru/php/archive.phtml?jrnid=smj&option_lang=eng&paperid=5024&wshow=paper), 1964; see also F. F. Yao's [MIT thesis](https://bitsavers.trailing-edge.com/pdf/mit/lcs/tr/MIT-LCS-TR-0121.pdf) for the distinction between ordered selection and selecting only the final order statistic.
- R. Beigel and J. Gill, [*Sorting n objects with a k-sorter*](https://www.cis.temple.edu/~beigel/papers/bg-ksort-ieeetoc.html).

## License

[MIT](LICENSE). Copyright © 2026 Christopher D. Long.
