"""Check the density adversary on n=r*k for every target m on one order.

From the repository root run python3 code/verify_density.py.
Only the standard library and the repository's simulator.py are required.
All combinatorial checks, including the per-vertex gain and height bounds,
use integer arithmetic. Logarithmic totals are independent numeric checks.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
import hashlib
import heapq
import json
import math
from pathlib import Path

from simulator import transitive


ROOT = Path(__file__).resolve().parents[1]
SIZES = [*range(2, 17), 24, 32, 48, 64, 96, 128]


def check(r: int, k: int, replay: bool):
    """Run to full resolution, checking all stopping times along the way."""
    n = r * k
    children = [set() for _ in range(n)]
    weight = [0] * n
    transcript = []
    roots = set()
    for head in range(0, n, k):
        row = list(range(head, head + k))
        transcript.append((row, row))
        roots.add(head)
        for i, v in enumerate(row):
            weight[v] = k - i
            if i + 1 < k:
                children[v].add(v + 1)

    output = []
    previous = [None] * n
    min_j = [k] * n
    touches = [0] * n
    q = 0
    total_gain = 0.0
    variation = [0.0] * n
    target_counts = []
    output_max_sum = output_variation = output_touches = root_log_sum = 0
    base_charge = height_charge = extra_charge = 0.0
    skipped_root_calls = 0
    total_height = true_leaves = exceptional_paths = terminal_groups = 0
    regular_transitions = regular_terminals = 0

    while roots:
        assert len(roots) >= 2
        q += 1
        # Scheduler in residual coordinates. An ancestor is always popped
        # before a descendant, so it suffices to push children as we go.
        ready = [(0, weight[v], v) for v in roots]
        heapq.heapify(ready)
        query = []
        while ready and len(query) < k:
            depth, _, v = heapq.heappop(ready)
            query.append(v)
            for u in children[v]:
                heapq.heappush(ready, (depth + 1, weight[u], u))
        selected = set(query)
        selected_roots = roots & selected
        assert len(selected_roots) == min(k, len(roots))
        if roots - selected:
            skipped_root_calls += 1
        inside = {v: children[v] & selected for v in query}
        outside = {v: children[v] - selected for v in query}
        leaves = {v for v in query if not children[v]}
        true_leaves += len(leaves)

        # D is the manuscript's a(v), counting the queried descendants
        # including the vertex itself.
        # Height counts vertices, with a dummy chain of length k appended
        # at each selected leaf of the full pre-query forest.
        D, height, second = {}, {}, {}
        for v in reversed(query):
            D[v] = 1 + sum(D[u] for u in inside[v])
            hs = sorted((height[u] for u in inside[v]), reverse=True)
            height[v] = 1 + (hs[0] if hs else (k if v in leaves else 0))
            second[v] = hs[1] if len(hs) >= 2 else 0
        assert sum(D[v] for v in selected_roots) == len(query)
        assert sum(second.values()) <= len(query) + k * len(leaves)
        total_height += sum(second.values())

        # Select the largest exact W/D at each restart and on descent.
        # Fixed smaller vertex IDs break ties.
        key = {v: (-Fraction(weight[v], D[v]), v) for v in query}
        restart = [key[v] for v in selected_roots]
        heapq.heapify(restart)
        paths = []
        while restart:
            _, v = heapq.heappop(restart)
            path = []
            while True:
                path.append(v)
                if outside[v] or not inside[v]:
                    for u in inside[v]:
                        heapq.heappush(restart, key[u])
                    break
                _, u = min(key[x] for x in inside[v])
                assert weight[u] * D[v] >= weight[v] * D[u]
                for x in inside[v] - {u}:
                    heapq.heappush(restart, key[x])
                v = u
            paths.append(path)

        answer = [v for path in paths for v in path]
        assert len(answer) == len(query) and set(answer) == selected
        position = {v: i for i, v in enumerate(answer)}
        assert all(position[v] < position[u] for v in query for u in inside[v])
        transcript.append((query, answer))

        # Compare consecutive appearances while still in the old forest.
        grouped = defaultdict(list)
        suffix = {}
        for path in paths:
            e = path[-1]
            d = len(path)
            # Reserve every ln(d/j) plus a unit to cover all 1/d terms
            # from the same path, even at intermediate stopping times.
            base = 1 + math.fsum(math.log(d / j) for j in range(1, d + 1))
            assert base <= d + 1e-10
            base_charge += base
            exceptional = e == answer[-1] or e in leaves
            if exceptional:
                exceptional_paths += 1
                assert d * math.log(k / d) <= k / 2
                extra_charge += d * math.log(k / d)
            for j, v in enumerate(reversed(path), 1):
                suffix[v] = j
                assert j <= D[v]
                old = previous[v]
                if old is not None:
                    old_j, endpoint, last_q, exceptional_before, old_d = old
                    increment = max(0.0, math.log(j / old_j))
                    variation[v] += increment
                    if not exceptional_before:
                        assert previous[endpoint][2] == last_q
                        assert len(children[endpoint]) >= 2
                        assert j <= old_j + 1 + second.get(endpoint, 0)
                        bound = math.log(old_d / old_j) + (1 + second.get(endpoint, 0)) / old_d
                        assert increment <= bound + 1e-10
                        grouped[endpoint].append((old_j, old_d, last_q))
                        regular_transitions += 1
                    else:
                        assert increment <= math.log(old_d / old_j) + math.log(k / old_d) + 1e-10
                min_j[v] = min(min_j[v], j)
                touches[v] += 1

        for e, pairs in grouped.items():
            assert len({t for _, _, t in pairs}) == 1
            assert len({j for j, _, _ in pairs}) == len(pairs)
            assert len({d for _, d, _ in pairs}) == 1
            assert len(pairs) <= pairs[0][1]
            height_charge += second.get(e, 0)

        for path in paths:
            e = path[-1]
            exceptional = e == answer[-1] or e in leaves
            for v in path:
                previous[v] = (suffix[v], e, q, exceptional, len(path))

        # Replace the queried ideal by the returned chain, retaining
        # all outside subtrees, then remove its resolved unary trunk.
        tail = None
        for v in reversed(answer):
            children[v] = outside[v]
            if tail is not None:
                children[v].add(tail)
            new_weight = 1 + sum(weight[u] for u in children[v])
            assert weight[v] <= new_weight
            assert new_weight * suffix[v] <= k * weight[v]
            total_gain += math.log(new_weight / weight[v])
            weight[v] = new_weight
            tail = v
        roots = (roots - selected_roots) | {answer[0]}
        assert sum(weight[v] for v in roots) == n - len(output)
        Q = r + q
        terminal = []
        while len(roots) == 1:
            v = next(iter(roots))
            assert weight[v] == n - len(output)
            output.append(v)
            target_counts.append(Q)
            # Every m resolved in this event has exactly this stopping Q.
            # The removed prefix U can include extra outputs after m.
            log_growth = max(0.0, math.log((n - len(output) + 1) / k))
            M = math.log(k / min_j[v])
            assert log_growth <= touches[v] * M + 1e-10
            if previous[v] is not None:
                variation[v] += math.log(k / previous[v][0])
            assert M <= variation[v] + 1e-10
            output_max_sum += M
            output_variation += variation[v]
            output_touches += touches[v]
            root_log_sum += math.sqrt(log_growth)
            assert root_log_sum <= math.sqrt(output_touches * output_max_sum) + 1e-7
            assert root_log_sum <= 2 * k * Q + 1e-7
            if previous[v] is not None and not previous[v][3]:
                terminal.append((v, *previous[v][:3]))
                regular_terminals += 1
            roots = children[v].copy()
        if terminal:
            terminal_groups += 1
            assert {e for _, _, e, _ in terminal} == {output[-1]}
            assert len({t for _, _, _, t in terminal}) == 1
            assert len(children[output[-1]]) >= 2
            assert all(output[-j] == v for v, j, _, _ in terminal)
            d = previous[output[-1]][4]
            assert d * math.log(k / d) <= k / 2
            extra_charge += d * math.log(k / d)

        # Verify the budget for the whole resolved set U after this call.
        assert true_leaves <= Q
        assert exceptional_paths <= Q
        assert terminal_groups <= q
        assert base_charge <= k * q + 1e-7
        assert height_charge <= total_height <= k * (q + Q)
        assert extra_charge <= (Q + q) * k / 2 + 1e-7
        assert output_variation <= base_charge + height_charge + extra_charge + 1e-7
        assert output_max_sum <= 4 * k * Q + 1e-7
        assert output_touches <= k * q

    assert sorted(output) == list(range(n))
    assert sum(touches) == output_touches
    assert len(target_counts) == n
    max_log_sum = math.fsum(math.log(k / j) for j in min_j)
    assert math.isclose(max_log_sum, output_max_sum, rel_tol=1e-10, abs_tol=1e-8)
    log_gain_exact = math.lgamma(n + 1) - r * math.lgamma(k + 1)
    assert math.isclose(total_gain, log_gain_exact, rel_tol=1e-10, abs_tol=1e-8)

    ranks = [0] * n
    for i, v in enumerate(output):
        ranks[v] = i
    assert all(sorted(query, key=ranks.__getitem__) == answer for query, answer in transcript)
    if replay:
        fixed = transitive(ranks, k=k, m=n, trace=True)
        assert fixed["count"] == len(transcript)
        assert fixed["top"] == output
        assert [(row["query"], row["result"]) for row in fixed["trace"]] == transcript
        # At the start of a reference call its metrics list contains exactly
        # the unresolved vertices. Its size therefore determines how many
        # targets stopped at the preceding call, including calls with no output.
        fixed_counts = []
        for call, row in enumerate(fixed["trace"], 1):
            resolved = n - len(row["metrics"])
            assert resolved >= len(fixed_counts)
            fixed_counts.extend([call - 1] * (resolved - len(fixed_counts)))
        fixed_counts.extend([fixed["count"]] * (n - len(fixed_counts)))
        assert fixed_counts == target_counts

    digest = hashlib.sha256(json.dumps(transcript, separators=(",", ":")).encode()).hexdigest()
    scale = 3 * (k + 1) if r == k else (n - 1) / (k - 1) * (1 + math.log(n, k))
    return {
        "n": n, "r": r, "k": k, "m": n, "queries": r + q, "post_row_queries": q,
        "targets_checked": len(target_counts),
        "calls_with_untouched_roots_after_rows": skipped_root_calls,
        "full_sort_theorem_lower_bound": round(root_log_sum / (2 * k), 9),
        "conjectural_scale": scale,
        "query_ratio": (r + q) / scale,
        "post_row_appearances": sum(touches),
        "regular_transitions": regular_transitions,
        "regular_terminal_appearances": regular_terminals,
        "terminal_groups": terminal_groups,
        "true_leaf_appearances": true_leaves,
        "exceptional_paths": exceptional_paths,
        "sum_second_heights": total_height,
        "sum_max_log_k_over_j": round(max_log_sum, 9),
        "log_growth": round(total_gain, 9),
        "static_order_checks": True,
        "independent_bitset_replay": replay,
        "transcript_sha256": digest,
    }, ranks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sizes", nargs="+", type=int, default=SIZES)
    parser.add_argument("--reference-max-k", type=int, default=32)
    parser.add_argument("--output", type=Path, default=ROOT / "results/density.json")
    parser.add_argument("--certificate-dir", type=Path, default=ROOT / "data/density")
    parser.add_argument("--certificate-sizes", type=int, nargs="*", default=[8, 32])
    args = parser.parse_args()
    if not __debug__:
        parser.error("run without -O so verification assertions remain enabled")
    if min(args.sizes) < 2:
        parser.error("capacities must be at least two")
    checks = []
    for k in sorted(set(args.sizes)):
        report, ranks = check(k, k, replay=k <= args.reference_max_k)
        if k in args.certificate_sizes:
            args.certificate_dir.mkdir(parents=True, exist_ok=True)
            dest = args.certificate_dir / f"density_n{k*k}_k{k}.json"
            certificate = {x: report[x] for x in ("n", "k", "m", "queries", "transcript_sha256")}
            certificate["ranks"] = ranks
            dest.write_text(json.dumps(certificate, indent=2) + "\n", encoding="utf-8")
            report["certificate"] = dest.name
        checks.append(report)
        print(f"k={k:3}  Q={report['queries']:5}  independent replay={report['independent_bitset_replay']}")
    totals = {
        "grid": "2 <= r <= 16, 2 <= k <= 19, r != k, n = r*k",
        "runs": 0, "runs_with_r_greater_than_k": 0,
        "independent_bitset_replays": 0,
        "queries": 0, "targets_checked": 0, "post_row_queries": 0,
        "calls_with_untouched_roots_after_rows": 0,
        "regular_transitions": 0, "regular_terminal_appearances": 0,
    }
    for r in range(2, 17):
        for k in range(2, 20):
            if r == k:
                continue
            report, _ = check(r, k, replay=True)
            totals["runs"] += 1
            totals["runs_with_r_greater_than_k"] += int(r > k)
            totals["independent_bitset_replays"] += int(report["independent_bitset_replay"])
            for field in totals.keys() & report.keys():
                totals[field] += report[field]
    print(f"Rectangles: {totals['runs']} independent replays, {totals['targets_checked']} targets")
    summary = {
        "status": "passed",
        "construction": "Maximize W/a at each restart and eligible descent. Break ties by least vertex ID.",
        "scope": "All targets on one static rank permutation per (r,k). Bitset replay compares queries, responses and all stopping times where flagged.",
        "inequalities": ["sum of M_v over resolved vertices <= 4*k*Q", "sum_{i=1}^m sqrt(max(0, ln((n-i+1)/k))) <= 2*k*Q"],
        "reference_max_k": args.reference_max_k,
        "rectangular_grid": totals,
        "total_targets_checked": totals["targets_checked"] + sum(x["targets_checked"] for x in checks),
        "runs": checks,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
