# BlitzRank conjectures

Query complexity of the BlitzRank tournament-graph scheduler: proofs, information lower bounds, explicit counterexamples, and reproducible computations.

For $n$ items, query capacity $k$, and an ordered target of $m$ items, the principal result is the **all-tournament bound**

$$
Q=O\!\left(\frac{n[1+\log\min\{k,m\}]+m\log m}{k}+m\right),
$$

with an absolute implied constant. It proves the order proposed in Conjecture 63 of the [BlitzRank paper](https://arxiv.org/html/2602.05448v4) for every fixed $k$, and for **every fixed $m$ uniformly over $k$**. In particular, top-three selection takes $O(n/k)$ queries under the specified scheduler, with a constant independent of $n$ and $k$.

**The full conjecture, with one constant independent of both $k$ and $m$, remains open.**

**Read:** [Research manuscript (PDF)](paper/query_bounds.pdf) · [LaTeX source](paper/query_bounds.tex) · [Model and scope](docs/model.md) · [Verification guide](docs/verification.md)

## Problem and status

Assume $n\ge2$, $2\le k\le n$, and $1\le m\le n$. A query reveals the induced tournament on at most $k$ selected items. In nontransitive inputs, the target order respects the strongly connected component (SCC) tiers; items in the same hidden SCC are tied. The scheduler orders unresolved SCCs by their numbers of predecessor SCCs, then descendant SCCs, with fixed ID ties, and queries one representative per selected SCC.

The conjectured scale is

$$
\mathcal B(n,k,m)=\frac{n-1}{k-1}+\frac{m-1}{k-1}\log_k m.
$$

| Question | Status |
|---|---|
| Conjecture 63 for each fixed $k$, on all tournaments | Proved; the implied constant may depend on $k$ |
| Conjecture 63 for each fixed $m$, uniformly over $k$ | Proved: $Q=O_m(n/k)$ |
| One constant valid for all $n,k,m$ | Open |
| Exact top-one count on every tournament | Proved: $\lceil(n-1)/(k-1)\rceil$ |
| Pairwise queries, arbitrary tournaments | Proved explicit bound below; every transcript has a transitive completion |
| Exact pairwise worst-case count for $m\le2$ | Proved and optimal |
| Exact pairwise Kislitsyn formula for all $m$ | Open; exhaustive verification through $n=8$ |
| Every compatible transitive shadow dominates its cyclic input | False; explicit five-item counterexample |
| Some transitive input always attains the overall worst case | Open for $k\ge3$ |
| Universal factor $1.25$ relative to the empirical reference curve | Impossible by information counting; explicit scheduler certificates also exceed it |

The proofs concern the paper's SCC-count scheduler. The released implementation uses a different reach-count convention on cyclic inputs; [model.md](docs/model.md) describes that distinction.

## Upper bounds and the forest structure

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

The remaining gap is substantial when both parameters grow. For example, at $n=k^2$ and $m=n$, the conjecture asks for $O(k)$ queries, while these upper bounds allow $O(k^2)$.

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

Finite ratios, including the larger compressed simulations in [empirical_counts.json](results/empirical_counts.json), do not disprove an unspecified big-$O$ constant.

## Reproduce the results

The verification scripts require Python 3.10 or later and use only the standard library. From the repository root:

```bash
make verify
```

This runs five checks and writes the reports in `results/`:

| Check | Scope |
|---|---|
| Fixed transitive certificates | Five inputs, up to $n=4096$; complete query/response agreement between independent engines |
| Complementary depth bound | 33,416 inputs and 96,633 nonfinal full queries |
| Epoch bound | All 1,024 tournaments on five vertices, across nine $(k,m)$ choices: 9,216 runs and 21,184 local transitions |
| Pairwise formula | All 46,232 permutations for $2\le n\le8$; 999 heavy-first inputs through $n=1000$, covering 500,499 targets |
| Shadows and entropy | Three exact transcripts, SCC compatibility, integer output counting, and $9^{32}>(9!)^5$ |

The finite checks support the implementations and certificates. The manuscript contains the arguments for the general upper bounds. [verification.md](docs/verification.md) gives individual commands, output paths, and the different verification levels used for larger simulations.

To rebuild the manuscript with [Tectonic](https://tectonic-typesetting.github.io/):

```bash
make paper
```

## Repository contents

| Path | Contents |
|---|---|
| [`paper/`](paper/) | Main proofs, compiled PDF, and LaTeX source |
| [`docs/`](docs/) | Oracle conventions, pairwise bounds, shadow counterexample, entropy arguments, and reproduction guide |
| [`code/`](code/) | Independent reachability/forest simulators and certificate verifiers |
| [`data/certificates/`](data/certificates/) | Fixed transitive permutations for direct replay |
| [`results/`](results/) | Verification reports and explicitly qualified computational counts |

## References

- S. Agrawal, T. H. Nguyen, and D. Kiela, [*BlitzRank: Principled Zero-shot Ranking Agents with Tournament Graphs*](https://arxiv.org/html/2602.05448v4), Algorithm 1 and Appendix K.
- [Authors' reference implementation](https://github.com/ContextualAI/BlitzRank/tree/076018cf6153608203029e29562c36f50273b348/blitzrank/engine/algorithms/tournament_graph), pinned for the model comparison.
- S. S. Kislitsyn, [*On the selection of the k-th element of an ordered set by pairwise comparisons*](https://www.mathnet.ru/php/archive.phtml?jrnid=smj&option_lang=eng&paperid=5024&wshow=paper), 1964; see also F. F. Yao's [MIT thesis](https://bitsavers.trailing-edge.com/pdf/mit/lcs/tr/MIT-LCS-TR-0121.pdf) for the distinction between ordered selection and selecting only the final order statistic.
- R. Beigel and J. Gill, [*Sorting n objects with a k-sorter*](https://www.cis.temple.edu/~beigel/papers/bg-ksort-ieeetoc.html).

## License

[MIT](LICENSE). Copyright © 2026 Christopher D. Long.
