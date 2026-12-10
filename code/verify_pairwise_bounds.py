#!/usr/bin/env python3
"""Independent verification of the pairwise BlitzRank forest process.

Only Python's standard library is required. The simulator uses a heap of
rooted trees, independently of the reachability and forest implementations
elsewhere in this repository.

Examples:
    python verify_pairwise_bounds.py
    python verify_pairwise_bounds.py --full
    python verify_pairwise_bounds.py --exhaustive-max-n 8 --heavy-max-n 1000

The exact Kislitsyn expression is tested as a conjecture about this scheduler;
finite checks do not prove it for all input sizes. Exhaustive enumeration grows
factorially, so increasing --exhaustive-max-n above 8 can be expensive.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from heapq import heapify, heappop, heappush
from pathlib import Path
import struct
import sys
import time


GROWTH_CONSTANT = 1.0 + math.log(2.0) / math.log(1.5)


class VerificationFailure(Exception):
    """A failed finite verification, with a reproducible diagnostic."""

    def __init__(self, diagnostic: dict):
        super().__init__(str(diagnostic))
        self.diagnostic = diagnostic


def simulate(n: int, ranks: tuple[int, ...] | list[int] | None = None):
    """Return all top-m query counts, final order, and full-trace digest.

    ranks[v] is the fixed rank of vertex v, with rank zero best. With ranks=None,
    the larger-tree-wins adversary is used, breaking equal-size ties by the
    smaller fixed vertex ID. Each query compares the two roots with smallest
    (subtree size, fixed ID). A sole root is output without a new comparison.

    The digest encodes each ordered query pair and its winner, so replaying a
    frozen final order checks the entire query/response transcript.
    """
    children = [[] for _ in range(n)]
    size = [1] * n
    roots = [(1, vertex) for vertex in range(n)]
    heapify(roots)
    comparisons = 0
    curve = []
    output_order = []
    digest = hashlib.sha256()
    while roots:
        if len(roots) == 1:
            _, vertex = heappop(roots)
            curve.append(comparisons)
            output_order.append(vertex)
            for child in children[vertex]:
                heappush(roots, (size[child], child))
            continue

        a, x = heappop(roots)
        b, y = heappop(roots)
        if ranks is None:
            winner, loser = (x, y) if (a > b or (a == b and x < y)) else (y, x)
        else:
            winner, loser = (x, y) if ranks[x] < ranks[y] else (y, x)

        digest.update(struct.pack("<QQQ", x, y, winner))
        children[winner].append(loser)
        size[winner] = a + b
        heappush(roots, (a + b, winner))
        comparisons += 1

    return curve, output_order, digest.hexdigest()


def kislitsyn_curve(n: int) -> list[int]:
    """H(n,m)=n-m+sum(ceil(log2(j)), j=n-m+2,...,n), for m=1,...,n."""
    current = n - 1
    curve = [current]
    for m in range(2, n + 1):
        current += (n - m + 1).bit_length() - 1
        curve.append(current)
    return curve


def check_proved_bounds(n: int, curve: list[int], case: dict) -> None:
    if curve[0] != n - 1:
        raise VerificationFailure({"check": "exact_top_one", "case": case, "curve": curve})
    top_two = n - 2 + (n - 1).bit_length()
    if curve[1] > top_two:
        raise VerificationFailure({"check": "top_two_upper_bound", "case": case,
                                   "actual": curve[1], "bound": top_two})
    log_n = math.log2(n)
    for m, actual in enumerate(curve, start=1):
        bound = n - m + (m - 1) * GROWTH_CONSTANT * log_n
        if actual > bound + 1e-9:
            raise VerificationFailure({"check": "proved_growth_bound", "case": case,
                                       "m": m, "actual": actual, "bound": bound})


def check_conjectural_equality(n: int, curve: list[int], case: dict) -> None:
    target = kislitsyn_curve(n)
    for m, (actual, conjectured) in enumerate(zip(curve, target), start=1):
        if actual != conjectured:
            raise VerificationFailure({"check": "conjectural_kislitsyn_equality",
                                       "case": case, "m": m, "actual": actual,
                                       "conjectured": conjectured})


def verify(exhaustive_max_n: int, heavy_max_n: int) -> dict:
    report = {
        "status": "running",
        "model": "k=2; roots ordered by subtree node count then fixed vertex ID",
        "proved_bound": "Q <= n-m + (m-1)*(1+ln(2)/ln(3/2))*log2(n)",
        "growth_constant": GROWTH_CONSTANT,
        "exact_top_one": "Q(n,2,1)=n-1 on every input",
        "exact_top_two_worst_case": "max Q(n,2,2)=n-2+ceil(log2(n))",
        "conjecture": {
            "expression": "H(n,m)=n-m+sum_{j=n-m+2}^n ceil(log2(j))",
            "claim": "the exact worst-case query count of the specified scheduler is H(n,m)",
            "status": "unproved in general; finite verification only",
            "attribution": "Kislitsyn ordered-top-m tree-selection bound; distinct from Hadian-Sobel kth-selection bound",
        },
        "exhaustive": {"maximum_n": exhaustive_max_n, "inputs": 0, "results": []},
        "heavy_first": {
            "maximum_n": heavy_max_n,
            "inputs": 0,
            "target_counts_checked": 0,
            "fixed_input_full_trace_replay": True,
            "sample_results": [],
        },
    }
    started = time.monotonic()
    try:
        for n in range(2, exhaustive_max_n + 1):
            maxima = [0] * n
            for ranks in itertools.permutations(range(n)):
                curve, _, _ = simulate(n, ranks)
                case = {"family": "exhaustive", "n": n, "ranks": ranks}
                check_proved_bounds(n, curve, case)
                for i, actual in enumerate(curve):
                    maxima[i] = max(maxima[i], actual)
                report["exhaustive"]["inputs"] += 1
            check_conjectural_equality(n, maxima, {"family": "exhaustive_maxima", "n": n})
            report["exhaustive"]["results"].append({
                "n": n, "permutations": math.factorial(n), "maximum_curve": maxima,
                "conjectured_curve": kislitsyn_curve(n), "equal": True,
            })

        sample_sizes = {2, 3, 4, 5, 8, 16, 32, 64, 100, 128, 256, 300, 512, 1000, heavy_max_n}
        for n in range(2, heavy_max_n + 1):
            curve, order, trace = simulate(n)
            case = {"family": "heavy_first", "n": n}
            check_proved_bounds(n, curve, case)
            check_conjectural_equality(n, curve, case)
            ranks = [0] * n
            for rank, vertex in enumerate(order):
                ranks[vertex] = rank
            replay_curve, replay_order, replay_trace = simulate(n, ranks)
            if (curve, order, trace) != (replay_curve, replay_order, replay_trace):
                raise VerificationFailure({"check": "frozen_order_full_trace_replay", "case": case})
            report["heavy_first"]["inputs"] += 1
            report["heavy_first"]["target_counts_checked"] += n
            if n in sample_sizes:
                report["heavy_first"]["sample_results"].append({
                    "n": n, "top_one": curve[0], "top_two": curve[1],
                    "full_sort": curve[-1], "conjectured_full_sort": kislitsyn_curve(n)[-1],
                    "trace_sha256": trace,
                })
        report["status"] = "passed"
    except VerificationFailure as error:
        report["status"] = "failed"
        report["failure"] = error.diagnostic
    report["seconds"] = time.monotonic() - started
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--exhaustive-max-n", type=int, default=8,
                        help="enumerate every permutation through this n (default: 8)")
    parser.add_argument("--heavy-max-n", type=int, default=300,
                        help="test and replay the heavy-first adversary through this n (default: 300)")
    parser.add_argument("--full", action="store_true",
                        help="use at least n=8 exhaustively and n=1000 for heavy-first")
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).resolve().parents[1]/'results'/'pairwise.json',
                        help="JSON output path (default: in results/)")
    args = parser.parse_args()
    if args.full:
        args.exhaustive_max_n = max(args.exhaustive_max_n, 8)
        args.heavy_max_n = max(args.heavy_max_n, 1000)
    if args.exhaustive_max_n < 2 or args.heavy_max_n < 2:
        parser.error("both maximum sizes must be at least 2")
    report = verify(args.exhaustive_max_n, args.heavy_max_n)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": report["status"], "output": str(args.output),
                      "exhaustive_inputs": report["exhaustive"]["inputs"],
                      "heavy_first_inputs": report["heavy_first"]["inputs"],
                      "seconds": report["seconds"]}, indent=2))
    return 0 if report["status"] == "passed" else 1


if __name__ == "__main__":
    sys.exit(main())
