"""Check the repeated part of the square lower bound, starting at F_(a-1).

This exercises the unpadded rotation and the variant with extra arms. It
does not simulate the large preprocessing construction. The graph is a
forest of live SCCs. Each contracted SCC retains its least original ID.
"""
from collections import Counter


def rotation(a, h, b, cycles):
    assert a >= 3 and h >= 2 and (b == 0 or b >= 2)
    k = a*h + b
    r = 2**(a-1)
    steps = cycles*r
    children = {}
    streams = {}

    def chain(n, label):
        start = len(children)
        for i in range(n):
            children[start+i] = {start+i+1} if i < n-1 else set()
            streams[start+i] = label
        return start

    def stem(u, length):
        result = [u]
        for _ in range(length-1):
            u, = children[u]
            result.append(u)
        return result

    # A forest is stored in its display order only for the response. Its
    # exact depth layers independently determine the actual queried set.
    labels = iter(range(r))

    def build(j):
        head = chain((cycles+2)*h, next(labels))
        if j:
            children[stem(head, h)[-1]].update(build(i) for i in range(j))
        return head

    roots = [build(i) for i in range(a-2, -1, -1)] + [build(0)]
    extras = [chain(steps+1, -1) for _ in range(b)]
    children[stem(roots[0], h-1)[-1]].update(extras)
    seen = Counter()
    direct = set()
    for t in range(steps):
        level, query = set(roots), set()
        for _ in range(h):
            assert not level & query
            query.update(level)
            level = {w for v in level for w in children[v]}
        assert len(query) == k

        # The old winner has the additional arm heads at depth h-1.
        y = stem(roots[0], h-1)[-1]
        assert set(extras) <= children[y]
        children[y].difference_update(extras)
        paths = [stem(root, h) for root in roots]
        word = sum(paths, [])
        assert set(word).union(extras) == query
        z = paths[1][-2]
        block = set([z] + extras)
        assert all(not ({u, v} <= block) for u, v in direct)
        ans = {v: i for i, v in enumerate(word)}
        for v in extras:
            ans[v] = ans[z]
        assert all(ans[u] <= ans[v] for u, v in direct
                   if u in ans and v in ans)
        # Direct arcs between block members retire immediately. The block
        # itself is feasible by a free directed cycle when b is positive.
        rep = min(block)
        if b:
            new_extras = []
            for x in extras:
                w, = children[x]
                new_extras.append(w)
            next_child = paths[1][-1]
            for v in block:
                del children[v]
            children[rep] = set(new_extras + [next_child])
            streams[rep] = streams[z]
            extras = new_extras
            if h == 2:
                paths[1][0] = rep
            else:
                children[paths[1][-3]] = {rep}
            paths[1][-2] = rep

        for p, q in zip(paths, paths[1:]):
            children[p[-1]].add(q[0])
        winner = paths[0]
        seen[streams[winner[0]]] += 1
        assert all(children[x] == {y} for x, y in zip(winner, winner[1:]))
        suffix = paths[1][0]
        # Descending ranks. Rank zero children are interchangeable, but
        # order the continuing row last for the rotation identity.
        def order(v):
            return (-len(children[stem(v,h)[-1]]),
                    streams[v] == streams[winner[0]])
        oldkids = children[winner[-1]] - {suffix}
        roots = [suffix] + sorted(oldkids, key=order)
        assert len(roots) == a
        for v in winner:
            del children[v]
        word = sum(paths[1:], [])
        direct = {(x, y) for x, y in direct if x in children and y in children}
        direct.update((u,v) for i,u in enumerate(word) for v in word[i+1:])
        if (t+1) % r == 0:
            assert len(seen) == r and set(seen.values()) == {(t+1)//r}
    return steps


def check_supply_arithmetic(a, k):
    """Check the estimates for large parameters with exact integers.

    Count all possible reserve sizes by intervals. There are far too many
    individual vertices to build even a single actual instance here.
    """
    r = 2**(a - 1)
    assert 10**9*r <= k < 2*10**9*r
    h = k//a - 1
    b = k - a*h
    assert a <= b < 2*a < h
    # Upper estimates for the total number of links and terminal rows.
    T = 2*(r + b + b*a*a + 3)
    disposable = 10*T + b*(a//3) + b*a*a
    assert T < 3*r and disposable < 31*r
    assert (b+2)//3 + 11 <= a
    assert (a//3)*h*100 > 16*k
    assert a*a*(h//2) - h > r*(a//4) + 1
    p0 = 2*k//201
    L = (11*p0 + 10*a - 1)//(10*a)
    assert 98*L > h+261
    assert 100*((p0//5) + T*a)*h < k*(p0//5)
    assert 100*260*(T+1) < k and 10*(h+260*(T+1)) < k
    p = p0
    for depth in range(a//2 + 5):
        if depth:
            p -= L
            for j in range(99, 261):
                if abs(p*j-k) < 100*r*j:
                    p = k//j - 100*r
        assert all(abs(p*j-k) >= 100*r*j for j in range(99, 261))
        assert 100*(p0-p) < 57*p0
        lo, hi = p-35*r, p+2
        assert 5*lo >= 2*p0
        d = k//hi
        assert 99 <= d == k//lo <= 259
        # Both affine slack functions are minimized at endpoints.
        assert k-d*hi >= 100*r and (d+1)*lo-k >= 100*r
    return a//2+5


if __name__ == '__main__':
    total = 0
    for a in range(3, 9):
        for h in (2, 3, 5):
            for b in (0, a, 2*a-1):
                total += rotation(a, h, b, 2)
    print('Verified', total, 'queries in 54 rotation tests')

    intervals = 0
    for exponent in (512, 1024, 2048, 4096):
        base = 10**9 * 2**(exponent-1)
        for capacity in (base, base*3//2+17, base*2-1):
            intervals += check_supply_arithmetic(exponent, capacity)
    print('Verified', intervals, 'supply intervals at 12 capacities')
