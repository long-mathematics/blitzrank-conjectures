# Verification guide

All commands below run from the repository root. The Python verifiers use only the standard library; Python 3.10 or later is sufficient. Assertions must remain enabled: do not run the verifiers with `python -O`.

## Complete verification suite

```bash
make verify
```

This is equivalent to the following commands:

```bash
python3 code/verify_certificates.py --large
python3 code/verify_depth_bound.py
python3 code/verify_epoch_extension.py
python3 code/verify_pairwise_bounds.py --full
python3 code/verify_shadow_entropy.py
```

The general theorems are proved in the [manuscript](../paper/query_bounds.pdf). These computations check the implementations, exact finite certificates, and local inequalities used in the proofs.

## Fixed transitive certificates

`verify_certificates.py` reads the five permutations in `data/certificates/`. In each file, `ranks[v]` is the true rank of vertex `v`, with zero preferred to all larger ranks. It independently executes the bitset reachability engine and the uncompressed forest engine, and compares **every selected query and every returned order** as well as the final count.

| $n$ | $k$ | $m$ | Queries |
|---:|---:|---:|---:|
| 100 | 10 | 100 | 43 |
| 256 | 16 | 256 | 72 |
| 800 | 10 | 800 | 566 |
| 1024 | 32 | 1024 | 155 |
| 4096 | 64 | 4096 | 331 |

The `--large` flag includes the 4096-item certificate; the default includes the other four. Output: [`results/certificates.json`](../results/certificates.json).

## Depth and comparability bound

`verify_depth_bound.py` checks all 32,768 tournaments on six vertices with $(k,m)=(3,6)$, followed by a seeded random grid. The complete run contains 33,416 inputs and 96,633 nonfinal full queries.

For each such query it checks $r\ge D$ and $a+kr\ge\binom{k}{2}$, where $D$ is the maximum queried residual depth, $r$ is the number of newly resolved original vertices, and $a$ counts newly comparable queried pairs. Output: [`results/depth_bound.json`](../results/depth_bound.json).

## Epoch bound

`verify_epoch_extension.py` runs all 1,024 tournaments on five vertices for $k\in\{2,3,4\}$ and $m\in\{1,3,5\}$. It checks 9,216 runs and 21,184 local epoch transitions, exact top-one counts, pairwise acyclicity, and the stated numerical bound.

The theorem's contraction count $M$ stops at the last prefinal output event. The verifier instead counts all contractions before the final query, which can include later contractions in the final epoch. This **safely overestimates** the theorem's $M$, whose coefficient is nonnegative. Thus the numerical bound check is a weaker valid inequality. The local epoch identities are checked directly. Output: [`results/epoch_bound.json`](../results/epoch_bound.json).

## Pairwise counts

`verify_pairwise_bounds.py --full` checks every permutation for $2\le n\le8$, totaling 46,232 inputs. The maximum count agrees with the conjectured Kislitsyn expression for every target in this range.

The heavy-first construction is checked for $2\le n\le1000$: 999 inputs and 500,499 target counts. Every constructed run is frozen into a fixed total order and replayed; complete query/response transcripts are compared through SHA-256 digests, alongside the output orders and all target counts. The default without `--full` stops this construction at $n=300$.

These checks do not prove the exact Kislitsyn formula for all sizes. Output: [`results/pairwise.json`](../results/pairwise.json).

## Shadows and entropy

`verify_shadow_entropy.py` verifies the strongly connected five-item tournament, its three-query transcript, the faster two-query shadow, and a transcript-matching shadow. It checks SCC compatibility and both ordered and unordered information bounds using integer arithmetic.

The necessary constant $8\ln9/\ln(9!)>5/4$ is certified by the exact integer comparison $9^{32}>(9!)^5$. The asymptotic lower-bound implication follows from the argument in [shadows_and_entropy.md](shadows_and_entropy.md). Output: [`results/shadow_entropy.json`](../results/shadow_entropy.json).

## Larger simulations

[`results/empirical_counts.json`](../results/empirical_counts.json) records a verification level for each calculation. The supplied fixed permutations have the strongest validation, with independent complete trace replay. Intermediate sizes have query-count agreement between the C++ uncompressed forest and the compressed Python forest. The largest cases use only the compressed engine, whose behavior was independently checked at smaller sizes.

For the heavy-first family $n=k^2,m=n$:

```bash
python3 code/compressed_simulator.py 64 128 256 512 1024
```

Optional arguments `2048 4096` reproduce the largest recorded instances and require more resources. This compressed engine assumes $k$ divides $n$; its command-line interface uses the square family automatically.

An independent uncompressed implementation can be compiled with a C++17 compiler:

```bash
mkdir -p build
c++ -std=c++17 -O3 code/forest_simulator.cpp -o build/forest_simulator
cd build
./forest_simulator outdesc 64 128 256
```

The numeric arguments are values of $k$ with $n=k^2$; an argument `N:K` selects explicit values. This executable also writes diagnostic CSV traces in its working directory. The larger uncompressed cases require more time and memory than the compressed simulator.

The increasing ratios in these data are finite evidence only. There is no asserted unbounded-ratio theorem.

## Manuscript

Install Tectonic and run:

```bash
make paper
```

The compiled manuscript is checked into `paper/query_bounds.pdf`; its editable source is `paper/query_bounds.tex`.
