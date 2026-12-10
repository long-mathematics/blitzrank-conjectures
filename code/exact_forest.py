"""Exact worst stopping curve for a fixed (n, k). Python 3.10+.

Run python3 code/exact_forest.py 7 3 or --check for independent tests.
The answers are coordinatewise maxima. Different targets can have
different worst tournaments. Use only for small instances.
"""
import argparse
from functools import lru_cache
from itertools import combinations, product


def possible_block(block, tested, ancestors):
    """The order of block is an old linear extension. Bits record old tests."""
    size = len(block)
    if size == 1:
        return True
    if size == 2:
        u, v = block
        return bool((ancestors[v] >> u & 1) and not (tested[u] >> v & 1))
    # All forward arcs are allowed. A nontrivial cut that cannot be crossed
    # backwards must be a prefix. A free pair permits either direction.
    frontier = 0
    for i, u in enumerate(block[:-1]):
        for j in range(size - 1, max(i, frontier), -1):
            if not (tested[u] >> block[j]) & 1:
                frontier = j
                break
        if frontier <= i:
            return False
        if frontier == size - 1:
            return True
    return True


def outcomes(A, ancestors, tested, transitive):
    """Generate each legal ordered partition once by peeling ideals."""
    if not A:
        yield ()
        return
    mask = sum(1 << v for v in A)
    lengths = (1,) if transitive else range(1, len(A) + 1)
    for length in lengths:
        for block in combinations(A, length):
            chosen = sum(1 << v for v in block)
            rest = mask ^ chosen
            if any(ancestors[v] & rest for v in block):
                continue
            if not possible_block(block, tested, ancestors):
                continue
            for tail in outcomes(tuple(v for v in A if rest >> v & 1),
                                 ancestors, tested, transitive):
                yield (block,) + tail


def worst(n, k, transitive=False):
    """Return a tuple of worst-case counts for m=1 through n."""
    assert 2 <= k <= n

    @lru_cache(None)
    def visit(par, weights, tested):
        size = len(par)
        N = sum(weights)
        if not size:
            return ()
        roots = [v for v, p in enumerate(par) if p == -1]
        assert roots
        if len(roots) == 1:
            root = roots[0]
            keep = [v for v in range(size) if v != root]
            p, w, e = pack(keep, par, weights, tested)
            return (0,) * weights[root] + visit(p, w, e)
        if size <= k:
            return (1,) * N

        anc = [0] * size
        sub = [1] * size
        for v, p in enumerate(par):
            while p >= 0:
                anc[v] |= 1 << p
                sub[p] += 1
                p = par[p]
        A = tuple(sorted(range(size), key=lambda v:
                         (anc[v].bit_count(), sub[v], v))[:k])
        best = [0] * N
        for blocks in outcomes(A, anc, tested, transitive):
            reps = tuple(map(min, blocks))
            owner = list(range(size))
            w, e = list(weights), list(tested)
            for block, u in zip(blocks, reps):
                w[u] = sum(weights[v] for v in block)
                for v in block:
                    owner[v] = u
            keep = [v for v in range(size) if owner[v] == v]
            p = [owner[v] if v >= 0 else -1 for v in par]
            clique = sum(1 << v for v in reps)
            prev = -1
            for u in reps:
                p[u] = prev
                prev = u
                if not transitive:
                    e[u] |= clique ^ (1 << u)
            continuation = visit(*pack(keep, p, w, e))
            for i, q in enumerate(continuation):
                best[i] = max(best[i], q + 1)
        assert all(best)
        return tuple(best)

    def pack(keep, par, weights, tested):
        # Relabel in increasing order of least original vertex ID.
        label = {v: i for i, v in enumerate(keep)}
        p = tuple(label.get(par[v], -1) for v in keep)
        w = tuple(weights[v] for v in keep)
        if transitive:
            return p, w, (0,) * len(keep)
        e = tuple(sum(1 << label[u] for u in keep if tested[v] >> u & 1)
                  for v in keep)
        return p, w, e

    ans = visit((-1,) * n, (1,) * n, (0,) * n)
    visit.cache_clear()
    return ans


def check_pair_merge():
    """A reversed edge between new representatives can close an old path."""
    from general_scc_verifier import run
    oracle = [1006, 1020, 888, 928, 1001, 192, 904, 260, 544, 160]
    assert all((oracle[i] >> j & 1) + (oracle[j] >> i & 1) == 1
               for i, j in combinations(range(10), 2))
    count, trace = run(oracle, 4, 10, trace=True)
    assert count == 6
    old, new = [step['reach_before'] for step in trace[4:6]]
    assert old[5] == old[6] == old[8] != old[9]
    assert old[5] >> 9 & 1 and new[5] == new[9]
    query = tuple(trace[4]['chosen'])
    tested, ancestors = [0] * 10, [0] * 10
    for step in trace[:4]:
        for u, v in combinations(step['chosen'], 2):
            tested[u] |= 1 << v
            tested[v] |= 1 << u
    for u in query:
        ancestors[u] = sum(1 << v for v in query if v != u and old[v] >> u & 1)
    assert query == (1, 5, 7, 9)
    assert ((1,), (5, 9), (7,)) in outcomes(query, ancestors, tested, False)
    assert not possible_block((1, 5), tested, ancestors)
    assert not possible_block((5, 7), tested, ancestors)
    print('Passed the n=10, k=4 two-component merge regression')


def check():
    check_pair_merge()
    from general_scc_verifier import run
    from itertools import permutations
    from general_scc_verifier import from_perm
    cases = 0
    for n in range(2, 7):
        pairs = list(combinations(range(n), 2))
        for transitive in (False, True):
            expected = {k: [0] * n for k in range(2, n + 1)}
            if transitive:
                inputs = (from_perm(p) for p in permutations(range(n)))
            else:
                def tournaments():
                    for bits in product((0, 1), repeat=len(pairs)):
                        edges = [0] * n
                        for (v, u), b in zip(pairs, bits):
                            if b:
                                v, u = u, v
                            edges[v] |= 1 << u
                        yield edges
                inputs = tournaments()
            for edges in inputs:
                for k, curve in expected.items():
                    q, trace = run(edges, k, n, trace=True)
                    for i, record in enumerate(trace, 1):
                        resolved = record['kappa'].count(n - 1)
                        for j in range(resolved, n):
                            curve[j] = max(curve[j], i)
                    assert q == len(trace)
            for k, curve in expected.items():
                got = worst(n, k, transitive)
                assert got == tuple(curve), (n, k, transitive, got, curve)
                cases += n
    print('Passed', cases, 'coordinatewise worst-case checks for n=2..6')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('n', type=int, nargs='?', default=7)
    parser.add_argument('k', type=int, nargs='?', default=3)
    parser.add_argument('--transitive', action='store_true')
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    if args.check:
        check()
    else:
        print(worst(args.n, args.k, args.transitive))
