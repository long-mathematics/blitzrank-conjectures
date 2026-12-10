"""Exact BlitzRank dagger simulator, initially optimized for transitive inputs.

Vertex IDs break ties. Edge u->v means u outranks v. Condensation metrics count
SCC vertices, whereas representative kappa counts original vertices.
"""
from __future__ import annotations

from dataclasses import dataclass
from math import log


def bits(x: int):
    while x:
        b = x & -x
        yield b.bit_length() - 1
        x -= b


def conjecture_scale(n: int, k: int, m: int) -> float:
    return (n - 1) / (k - 1) + (m - 1) / (k - 1) * log(m, k)


def transitive(ranks, k=2, m=None, trace=False, limit=None):
    """ranks[v] is true rank, smaller better; unique integer ranks required."""
    n = len(ranks)
    m = n if m is None else m
    inc = [0] * n
    out = [0] * n
    runs = [] if trace else None
    count = 0
    allmask = (1 << n) - 1
    while True:
        ni = [x.bit_count() for x in inc]
        no = [x.bit_count() for x in out]
        top = sorted(range(n), key=lambda u: (ni[u], u))[:m]
        if all(ni[u] + no[u] == n - 1 for u in top):
            return dict(count=count, trace=runs, inc=inc, out=out, top=top)
        cand = [u for u in range(n) if ni[u] + no[u] != n - 1]
        cand.sort(key=lambda u: (ni[u], no[u], u))
        query = cand[:k]
        result = sorted(query, key=lambda u: ranks[u])
        if trace:
            runs.append(dict(query=query, result=result,
                             metrics=[(u, ni[u], no[u]) for u in cand]))
        for u, v in zip(result, result[1:]):
            if out[u] >> v & 1:
                continue
            pred = inc[u] | (1 << u)
            succ = out[v] | (1 << v)
            for a in bits(pred):
                out[a] |= succ
            for b in bits(succ):
                inc[b] |= pred
        count += 1
        if limit is not None and count >= limit:
            return dict(count=count, trace=runs, inc=inc, out=out, top=top,
                        limit=True)


def tournament(edges, k=2, m=None, trace=False, limit=None):
    """edges[u] bitset of beaten vertices in a fixed underlying tournament.

    Reference implementation: compute SCCs and condensation from maintained
    reachability; closure insertion works for cyclic graphs as well.
    """
    n = len(edges)
    m = n if m is None else m
    reach = [1 << u for u in range(n)]  # reflexive closure
    inc = [1 << u for u in range(n)]
    count = 0
    runs = [] if trace else None
    allmask = (1 << n) - 1
    while True:
        kappa = [(reach[u] | inc[u]).bit_count() - 1 for u in range(n)]
        ni = [inc[u].bit_count() - 1 for u in range(n)]
        top = sorted(range(n), key=lambda u: (ni[u], u))[:m]
        if all(kappa[u] == n - 1 for u in top):
            return dict(count=count, trace=runs, reach=reach, inc=inc, top=top)
        unassigned = allmask
        components = []
        while unassigned:
            u = (unassigned & -unassigned).bit_length() - 1
            comp = reach[u] & inc[u]
            components.append(comp)
            unassigned &= ~comp
        comp_reps = sum(comp & -comp for comp in components)
        # Fixed SCC ID is the smallest vertex ID. Original paper says fixed ID.
        cand = []
        for comp in components:
            verts = list(bits(comp))
            if all(kappa[u] == n - 1 for u in verts):
                continue
            a = verts[0]
            ci = (inc[a] & comp_reps).bit_count() - 1
            co = (reach[a] & comp_reps).bit_count() - 1
            rep = min(verts, key=lambda u: (kappa[u], u))
            cand.append((ci, co, a, rep))
        cand.sort()
        query = [x[3] for x in cand[:k]]
        if trace:
            runs.append(dict(query=query, candidates=cand,
                             components=components, kappa=kappa, ni=ni))
        for u in query:
            for v in query:
                if u == v or not (edges[u] >> v & 1) or reach[u] >> v & 1:
                    continue
                pred = inc[u]
                succ = reach[v]
                for a in bits(pred):
                    reach[a] |= succ
                for b in bits(succ):
                    inc[b] |= pred
        count += 1
        if limit is not None and count >= limit:
            return dict(count=count, trace=runs, reach=reach, inc=inc, top=top,
                        limit=True)


def tournament_from_ranks(ranks):
    return [sum(1 << v for v in range(len(ranks)) if ranks[u] < ranks[v])
            for u in range(len(ranks))]


if __name__ == '__main__':
    import random
    for n in range(2, 22):
        for k in range(2, min(7, n + 1)):
            p = list(range(n))
            random.Random(n * 31 + k).shuffle(p)
            for m in {1, min(3, n), n}:
                a = transitive(p, k, m)
                b = tournament(tournament_from_ranks(p), k, m)
                assert a['count'] == b['count'], (n, k, m, a['count'], b['count'])
                assert a['top'] == b['top']
    print('Independent transitive and general-tournament engines agree.')
