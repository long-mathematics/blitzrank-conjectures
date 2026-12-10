#!/usr/bin/env python3
"""Replay a shadow counterexample and check exact decision-tree arithmetic.

Requires Python's standard library and a sibling general_scc_verifier.py.
The default JSON output is written in results/.  The program verifies
finite certificates; the asymptotic information argument is in the companion
docs/shadows_and_entropy.md, not inferred from numerical experiments.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

from general_scc_verifier import from_perm, run


def check(condition: bool, message: str) -> None:
    """Keep certificate checks enabled even under python -O."""
    if not condition:
        raise AssertionError(message)


def closure(oracle: list[int]) -> list[int]:
    reach = [row | (1 << vertex) for vertex, row in enumerate(oracle)]
    for middle in range(len(oracle)):
        for source in range(len(oracle)):
            if reach[source] & (1 << middle):
                reach[source] |= reach[middle]
    return reach


def check_tournament(oracle: list[int]) -> None:
    n = len(oracle)
    check(all(0 <= row < (1 << n) for row in oracle), "Invalid bit mask")
    for u in range(n):
        check(not (oracle[u] & (1 << u)), "Self edge")
        for v in range(u + 1, n):
            check(
                bool(oracle[u] & (1 << v)) != bool(oracle[v] & (1 << u)),
                f"Pair {u}, {v} is not oriented exactly once",
            )


def is_shadow(oracle: list[int], order: list[int]) -> bool:
    """A shadow preserves the hidden tournament's SCC tier order."""
    n = len(oracle)
    if sorted(order) != list(range(n)):
        return False
    position = {vertex: rank for rank, vertex in enumerate(order)}
    reach = closure(oracle)
    return all(
        position[u] < position[v]
        for u in range(n)
        for v in range(n)
        if (reach[u] & (1 << v)) and not (reach[v] & (1 << u))
    )


def summarize_run(oracle: list[int], k: int, m: int) -> dict:
    count, records = run(oracle, k, m, trace=True)
    queries = []
    for record in records:
        selected = record["chosen"]
        mask = sum(1 << vertex for vertex in selected)
        order = sorted(
            selected, key=lambda vertex: -(oracle[vertex] & mask).bit_count()
        )
        check(
            all(
                oracle[u] & (1 << v)
                for i, u in enumerate(order)
                for v in order[i + 1 :]
            ),
            "This certificate expects every individual response to be transitive",
        )
        queries.append({"selected": selected, "response_order": order})
    check(count == len(queries), "Count and trace length disagree")
    return {"query_count": count, "queries": queries}


def ceil_log_integer(states: int, alphabet: int) -> int:
    """Exact ceil(log(states)/log(alphabet)), avoiding floating-point rounding."""
    check(states >= 1 and alphabet >= 2, "Invalid counting parameters")
    count, power = 0, 1
    while power < states:
        count += 1
        power *= alphabet
    check(power >= states, "Insufficient leaves")
    check(count == 0 or power // alphabet < states, "Nonminimal exponent")
    return count


def information_case(n: int, k: int, m: int) -> dict:
    check(2 <= k <= n and 1 <= m <= n, "Invalid n, k, m")
    ordered_states = math.factorial(n) // math.factorial(n - m)
    unordered_states = math.comb(n, m)
    alphabet = math.factorial(k)
    return {
        "n": n,
        "k": k,
        "m": m,
        "query_outcome_cap_on_transitive_inputs": alphabet,
        "ordered_output_states": ordered_states,
        "unordered_output_states": unordered_states,
        "ordered_information_lower_bound": ceil_log_integer(ordered_states, alphabet),
        "unordered_information_lower_bound": ceil_log_integer(unordered_states, alphabet),
    }


def verify() -> dict:
    wins = [[4], [0, 2, 3], [0], [0, 2], [1, 2, 3]]
    oracle = [sum(1 << other for other in beaten) for beaten in wins]
    check_tournament(oracle)
    check(all(row == 31 for row in closure(oracle)), "Hidden tournament is not strongly connected")

    fast_order = [3, 4, 0, 1, 2]
    matching_order = [4, 1, 3, 2, 0]
    check(is_shadow(oracle, fast_order), "Fast order is not an SCC-respecting shadow")
    check(is_shadow(oracle, matching_order), "Matching order is not an SCC-respecting shadow")

    original = summarize_run(oracle, 3, 3)
    fast = summarize_run(from_perm(fast_order), 3, 3)
    matching = summarize_run(from_perm(matching_order), 3, 3)
    check(original["query_count"] == 3, "Expected three original queries")
    check(fast["query_count"] == 2, "Expected two fast-shadow queries")
    check(matching == original, "The matching shadow must reproduce the complete trace")
    check(
        fast["queries"]
        == [
            {"selected": [0, 1, 2], "response_order": [0, 1, 2]},
            {"selected": [3, 4, 0], "response_order": [3, 4, 0]},
        ],
        "Unexpected fast-shadow query or response",
    )
    check(
        original["queries"]
        == [
            {"selected": [0, 1, 2], "response_order": [1, 2, 0]},
            {"selected": [3, 4, 1], "response_order": [4, 1, 3]},
            {"selected": [3, 2, 0], "response_order": [3, 2, 0]},
        ],
        "Unexpected original query or response",
    )

    cases = [information_case(*triple) for triple in [(4, 4, 4), (5, 3, 3), (25, 5, 3)]]
    check(
        [(case["ordered_information_lower_bound"], case["unordered_information_lower_bound"])
         for case in cases] == [(1, 0), (3, 2), (2, 2)],
        "Information-bound examples disagree with exact integer arithmetic",
    )

    k = 9
    r9 = (k - 1) * math.log(k) / math.log(math.factorial(k))
    check(1.37306932 < r9 < 1.37306933, "Unexpected numerical R_9")
    # R_9 > 5/4 is equivalent to this exact integer inequality.
    exact_r9_gt_five_fourths = k ** (4 * (k - 1)) > math.factorial(k) ** 5
    check(exact_r9_gt_five_fourths, "Exact R_9 > 5/4 certificate failed")

    return {
        "status": "passed",
        "model": "Conjecture 63 scheduler; full induced-tournament oracle; fixed vertex-ID ties",
        "shadow_counterexample": {
            "n": 5,
            "k": 3,
            "m": 3,
            "outgoing_neighbors": wins,
            "hidden_tournament_strongly_connected": True,
            "original": original,
            "fast_shadow": {"order": fast_order, **fast},
            "matching_shadow": {"order": matching_order, **matching},
            "conclusion": "Arbitrary-shadow domination fails; existence of a slower shadow is not refuted.",
        },
        "information_bound_cases": cases,
        "uniform_constant_obstruction": {
            "k": k,
            "R_k_formula": "(k-1)*ln(k)/ln(k!)",
            "R_9_approximation": r9,
            "exact_R_9_gt_5_over_4_check": exact_r9_gt_five_fourths,
            "exact_integer_inequality": "9^32 > (9!)^5",
            "interpretation": "The asymptotic proof, supplied in the notes, forces C >= R_9 for a uniform multiplicative bound.",
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path,
        default=Path(__file__).resolve().parents[1]/'results'/'shadow_entropy.json',
        help="JSON certificate path (default: in results/)",
    )
    args = parser.parse_args()
    result = verify()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print("Passed: three shadow traces, exact information-bound examples, and R_9 > 5/4.")
    print(args.output)


if __name__ == "__main__":
    main()
