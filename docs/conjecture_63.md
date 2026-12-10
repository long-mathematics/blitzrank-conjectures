# Conjecture 63 and the cost of uniformity

Christopher D. Long

**The proposed upper bound fails with one constant independent of $`n,k,m`$.** A family of fixed total orders suffices. The positive results for fixed $`k`$ and fixed $`m`$ both hold over arbitrary tournaments. The disproof and these two positive results are independent of the longer [three-parameter proof](transitive_characterization.md).

## Statement and scope

Agrawal, Nguyen and Kiela formulate the top-$`m`$ query-complexity conjecture in [Appendix K.3 of arXiv:2602.05448v4](https://arxiv.org/html/2602.05448v4#A11.SS3). Let $Q_G(n,k,m)$ count calls by their deterministic BlitzRank† scheduler on a hidden tournament $G$. Write $Q_{\rm all}$ for the maximum over all such $G$ and $Q_{\rm tr}$ for the maximum over total orders. Thus $Q_{\rm tr}\le Q_{\rm all}$.

The legal triples satisfy $n\ge2$, $2\le k\le n$ and $1\le m\le n$. The algorithm requests the induced tournament on up to $k$ items. On total orders it receives their complete ranking. The required output is the ordered top $m$, with ties allowed within a strongly connected component of a hidden tournament. See the [model and stopping rule](model.md) for details.

Put

$$
\mathcal B(n,k,m)
=\frac{n-1}{k-1}+\frac{m-1}{k-1}\log_k m.
$$

The uniform reading asks whether there is an absolute $C$ such that $Q_{\rm all}(n,k,m)\le C\mathcal B(n,k,m)$ on every legal triple. Stating the quantifier on $C$ matters.

| Parameters allowed to determine $C$ | Result for arbitrary tournaments | Where proved |
|---|---|---|
| None | False even for transitive inputs | [Counterexample, Corollary 2](../paper/uniform_counterexample.pdf) |
| $k$ alone | True for all $n,m$ | [Epoch bounds, Theorem 4](../paper/query_bounds.pdf) |
| $m$ alone | True for all $n,k$ | [Epoch bounds, Corollary 6](../paper/query_bounds.pdf) |

The source calls this **Conjecture 63** in [v3](https://arxiv.org/html/2602.05448v3) and [v4](https://arxiv.org/html/2602.05448v4). The earlier [v1](https://arxiv.org/pdf/2602.05448v1#page=29) and [v2](https://arxiv.org/html/2602.05448v2) state **Conjecture 49** for Algorithm 2 on transitive inputs. Their displayed scale includes an extra $(m-1)/(k-1)$, bounded by the first term of $\mathcal B$. The result recorded here concerns the scheduler and oracle specified in v4.

## The disproof in one calculation

[Theorem 1 of the counterexample manuscript](../paper/uniform_counterexample.pdf) constructs one permutation $\pi$ for each $n=rk$, $r,k\ge2$ integral, such that **all** $m$ satisfy

```math
Q_\pi(n,k,m)\ge
\frac{1}{2k}\sum_{i=1}^{m}
\sqrt{\max\!\left\{0,\ln\frac{n-i+1}{k}\right\}}.
```

Take $n=m=k^2$. At least half the summands are at least $\sqrt{\ln(k/2)}$, whereas $\log_k(k^2)=2$. Consequently

$$
\mathcal B(k^2,k,k^2)=3(k+1),\qquad
\frac{Q_{\rm all}(k^2,k,k^2)}{\mathcal B(k^2,k,k^2)}
\ge \frac{Q_\pi(k^2,k,k^2)}{3(k+1)}
\ge \frac{k}{12(k+1)}\sqrt{\ln(k/2)}
\longrightarrow\infty .
$$

The same permutation also works at $m=\lfloor k^2/(\ln k)^{1/4}\rfloor$. Eventually $m\le n/2$, so every summand is at least $\sqrt{\ln(k/2)}$. This gives $\Omega(k(\ln k)^{1/4})$ calls against $\mathcal B\le3(k+1)$ even though $m/n\to0$.

The construction orders the selected vertices along paths in the forest of known comparisons. Its choice of paths limits the rate at which the number of known descendants can grow. Each reply preserves the old comparisons, so the final order reproduces the entire run. The [LaTeX proof](../paper/uniform_counterexample.tex), [permutations](../data/density/) and [replay program](../code/verify_density.py) are available separately. The divergence follows from the inequality for unbounded $k$, independently of finite computations.

## Why fixing either parameter works

The [epoch estimate](../paper/query_bounds.tex) holds for arbitrary tournaments with an absolute implied constant,

```math
Q_{\rm all}=O\!\left(
\frac{n[1+\ln\min\{k,m\}]+m\ln m}{k}+m
\right).
```

* With $k$ fixed this is $O_k(n+m\ln m)$. For $m\ge2$ we have $m-1\ge m/2$, and the $m=1$ case follows from the first term. Hence the bound is $O_k(\mathcal B)$.
* With $m$ fixed it is $O_m(n/k)$ because $n/k\ge1$. The first output alone requires $\lceil(n-1)/(k-1)\rceil$ calls. In particular ordered top-three selection costs $\Theta(n/k)$ uniformly over capacities.

## How large must the fixed-capacity constant be?

Define the least admissible constant on total orders by

$$
C_{\rm tr}(k)=\sup_{n\ge k,\ 1\le m\le n}
\frac{Q_{\rm tr}(n,k,m)}{\mathcal B(n,k,m)}.
$$

Then **$C_{\rm tr}(k)=\Theta(\ln k)$**. Only the [uniform upper bound](uniform_bounds.md) and [large-window lower bound](large_windows.md) are needed for this conclusion.

For the lower estimate, take $n=m=k^2$ in the large-window construction. It gives $\Omega(k\ln k)$ calls while the denominator is $3(k+1)$. For the upper estimate, use $m\ln(n/m)\le n/e$ and $k\ge2$ to get

$$
m\ln(2n/k)\le m\ln n\le m\ln m+n/e.
$$

Thus $Q_{\rm tr}=O((n+m\ln m)/k)$. The first summand is at most $\mathcal B$, and the second is at most $2(\ln k)\mathcal B$ for $m\ge2$ and zero for $m=1$. This proves the upper estimate uniformly. For arbitrary tournaments the same lower estimate on the required constant follows by inclusion.

## Consequences of the three-parameter characterization

The [longer research proof](transitive_characterization.md) is pending independent verification. It gives

```math
Q_{\rm tr}(n,k,m)=\Theta\!\left(\frac{n+m\ln(2n/k)}{k}\right)
```

for every triple. The maximizing permutation may depend on $m$. Two consequences make the roles of $k$ and $m$ explicit.

**Crossover.** The two costs are equal when $m=n/\ln(2n/k)$. For $m\ln(2n/k)\le n$ the order is $\Theta(n/k)$. Above that threshold the order is $\Theta((m/k)\ln(2n/k))$. If the threshold exceeds $n$, all feasible targets belong to the first regime.

**Ratio on any triple.** Put $x=(m/n)\ln(2n/k)$ and $a=\ln k$. Uniformly,

```math
\mathcal B\asymp\frac nk(1+x/a),
\qquad
\frac{Q_{\rm tr}}{\mathcal B}
\asymp \frac{1+x}{1+x/a}
\asymp 1+\min\{x,a\}.
```

Indeed $\mathcal B\asymp(n+m\ln m/a)/k$ by the elementary bounds above. In this expression replacing $m\ln m$ by $m\ln(2n/k)$ changes the numerator by at most a constant times $n$, since the difference before division by $a$ is $m\ln(n/m)-m\ln(k/2)$, and $a\ge\ln2$. Both numerators are at least $n$. The final comparison follows by splitting at $x=a$.

For example, $n=k^2$ and $m=\lfloor k^2/\sqrt{\ln k}\rfloor$ yield $Q_{\rm tr}=\Theta(k\sqrt{\ln k})$ and $\mathcal B=\Theta(k)$. This example already follows from the large-window range.

## Remaining question

Does $Q_{\rm all}=O((n+m\ln(2n/k))/k)$ hold uniformly? The [current bound](uniform_bounds.md) leaves a gap for some partial targets. A sharp answer would address the order of growth. Exact equality of the two worst-case counts at every triple is stronger. The [five-item shadow counterexample](shadows_and_entropy.md) concerns a particular compatible total order and leaves this equality open.
