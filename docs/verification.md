# Verification guide

All commands below run from the repository root. The Python verifiers use only the standard library; Python 3.10 or later is sufficient. Assertions must remain enabled: do not run the verifiers with `python -O`.

## Complete verification suite

```bash
make verify
```

This is equivalent to the following commands:

```bash
python3 code/verify_density.py
python3 code/verify_certificates.py --large
python3 code/verify_depth_bound.py
python3 code/verify_epoch_extension.py
python3 code/verify_pairwise_bounds.py --full
python3 code/verify_shadow_entropy.py
python3 code/exact_forest.py --check
python3 code/verify_rotation.py
python3 code/verify_transitive_rotation.py
```

See the [uniform bounds](uniform_bounds.md), [square lower bound](square_lower.md), [large-$`n`$ analysis](large_n_lower.md), [transitive counterexample](../paper/uniform_counterexample.pdf) and [epoch analysis](../paper/query_bounds.pdf). These computations check the implementations, exact finite certificates, and local inequalities used in the proofs.

## Transitive counterexample

[Theorem 1 and its proof](../paper/uniform_counterexample.pdf) use one permutation for all $m$ at each $n=rk$. The [verifier](../code/verify_density.py) constructs the full order using exact rational comparisons of $W(v)/a(v)$ and breaks ties by least ID. It checks the selected paths, integer subtree growth and height inequalities, and the bound on successive path parameters. It uses floating point to cross-check the logarithmic sums, the $4kQ$ bound, and the theorem at every stopping target.

The default run checks 59,115 targets across 276 permutations.

- The 21 square cases have $n=k^2$ with $k=2,\ldots,16,24,32,48,64,96,128$.
- The 255 other cases use $2\le r\le16$, $2\le k\le19$ and $r\ne k$. These include 105 cases with $r>k$.
- All 276 runs are checked against their fixed final rank orders. For all 255 nonsquare cases and the 17 square cases through $k=32$, a separate bitset engine replays every query, response, and stopping time. The four larger squares use the construction engine and fixed-order checks.

| $k$ | $n=m=k^2$ | Queries | Proposed scale $3(k+1)$ |
|---:|---:|---:|---:|
| 8 | 64 | 38 | 27 |
| 16 | 256 | 84 | 51 |
| 32 | 1,024 | 187 | 99 |
| 64 | 4,096 | 407 | 195 |
| 128 | 16,384 | 882 | 387 |

The report is [density.json](../results/density.json). The fixed orders for [64 items](../data/density/density_n64_k8.json) and [1,024 items](../data/density/density_n1024_k32.json) include the SHA-256 digest of the full transcript. The extension to arbitrary input sizes in Corollary 8 is analytic. The verifier's grid covers multiples of $k$.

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

`verify_epoch_extension.py` runs all 1,024 tournaments on five vertices for $`k\in\{2,3,4\}`$ and $`m\in\{1,3,5\}`$. It checks 9,216 runs and 21,184 local epoch transitions, exact top-one counts, pairwise acyclicity, and the stated numerical bound.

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

The ratios in this file concern different input families from the path construction in the [proof of nonuniformity](../paper/uniform_counterexample.pdf).

## Manuscripts

Install Tectonic and run:

```bash
make paper
```

Both manuscripts are checked into the paper directory as PDFs with their editable LaTeX sources.


## Exact finite values and rotation tests

```bash
python3 code/exact_forest.py --check
python3 code/exact_forest.py 8 3
python3 code/exact_forest.py 8 3 --transitive
python3 code/verify_rotation.py
python3 code/verify_transitive_rotation.py
```

The [exact recurrence](uniform_bounds.md) uses ordered SCC partitions of the queried ideal and checks which pairs have already been compared. Its independent test compares all 140 target-specific worst cases for sizes two through six with direct enumeration, including both unrestricted tournaments and total orders. Each reported tuple is indexed by increasing target size, starting at one. Each coordinate may use its own worst input. The running time grows exponentially.

The [square lower bound](square_lower.md) has a repeated operation that advances one stream and reproduces the same forest shape. The rotation check starts with that shape and runs two complete cycles for every combination of three to eight main roots, stem lengths 2, 3, 5 and three choices for the number of extra arms. It checks 4,536 queries. The same program checks 11,580 intervals of possible supply widths at twelve large capacities using integer arithmetic. These tests cover the resource inequalities and the repeating configuration. The full initialization from isolated vertices is justified by the written proof.


## Audit of the three-parameter result

The [short disproof](conjecture_63.md#the-disproof-in-one-calculation) uses only the path construction in the [counterexample manuscript](../paper/uniform_counterexample.pdf). The [proof map](transitive_characterization.md) separates three lower-bound arguments for the sharper result. The old square construction with contractions and the older logarithm-squared error estimate are independent companion results. The transitive proof uses the large-window argument, the smooth potential and the intermediate-range construction. The lower-bound witnesses are fixed total orders, potentially different for different stopping targets.

* **Upper bounds.** The checks on the proof concern the ancestor-ideal invariant, accounting for the last call, the potential loss under contractions, disjoint subtrees at a fixed depth, and the transitive exclusion of vertices with many unmarked ancestors. No change to the asymptotic upper estimates was required.
* **Exact recurrence.** The previous transition excluded every merger of two old components. A previously established path and an untested edge between the current representatives can create such a merger. The [ten-vertex witness](uniform_bounds.md) is replayed in the exact solver's check, alongside the 140 independently enumerated coordinates through six vertices. This affects the cyclic transition rule. No transitive query can make a merger.
* **Preparation.** At a partial level a selected row head may have its spine parent still needed as a marker. The [collection proof](collection.md) keeps such heads after their parents. Its two guard lengths avoid cutting across the list of private markers. The output accounting treats the first row separately if the second head is still untouched. These are mathematical checks.
* **Rotation.** The [transitive verifier](../code/verify_transitive_rotation.py) explicitly rewrites child lists, checks every query by depth and then subtree size and ID, checks every answer against ancestor order, deletes the resolved prefix and checks the winner sequence or counts. There are 27,204 queries in 180 cases covering every remainder for heights one through eight with four through eight roots. Another 13,104 queries cover twelve two-level cases, with three different heavy-stream positions in each parameter set. These small tests use extended stream lengths to exercise multiple periods. They start at the prescribed forests.

The tests do not include an end-to-end simulation of the postorder assembly, navigation, collection and bank operations at the asymptotic parameter sizes. The claim of uniformity rests on the proofs. No formal proof assistant or independent external review is claimed.
