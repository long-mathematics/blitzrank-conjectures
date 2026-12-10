"""Check both transitive rotations on explicit forests, after assembly."""
from collections import Counter


class Run:
    def __init__(self, h, capacity):
        self.h, self.k = h, capacity
        self.child = {}
        self.stream = {}
        self.calls = 0

    def row(self, length, label):
        v = len(self.child)
        for i in range(v, v + length):
            self.child[i] = [i+1] if i+1 < v+length else []
            self.stream[i] = label
        return v

    def stem(self, x, h):
        out = [x]
        while len(out) < h:
            out.append(self.child[out[-1]][0])
        return out

    def tree(self, j, supply):
        v = supply()
        self.child[self.stem(v, self.h)[-1]].extend(
            self.tree(i, supply) for i in range(j))
        return v

    def forest(self, j, supply):
        return [self.tree(i, supply) for i in reversed(range(j))] + [supply()]

    def size(self, v):
        todo = [v]
        for u in todo:
            todo.extend(self.child[u])
        return len(todo)

    def query(self, order):
        # Independently select all levels until the first partial one.
        k = self.k
        layer = list(self.roots)
        selected = set()
        while len(layer) <= k - len(selected):
            assert layer
            selected.update(layer)
            if len(selected) == k:
                break
            layer = [w for v in layer for w in self.child[v]]
        if len(selected) < k:
            layer.sort(key=lambda v: (self.size(v), v))
            selected.update(layer[:k-len(selected)])
        assert selected == set(order) and len(order) == k
        pos = {v: i for i, v in enumerate(order)}
        for v in order:
            assert all(pos[v] < pos[w] for w in self.child[v] if w in pos)
            self.child[v] = [w for w in self.child[v] if w not in pos]
        for v, w in zip(order, order[1:]):
            self.child[v].append(w)
        self.roots = set(self.roots).difference(selected) | {order[0]}
        removed = []
        while len(self.roots) == 1:
            v, = self.roots
            removed.append(v)
            self.roots = set(self.child[v])
        self.calls += 1
        return removed


def remainder(a, h, b):
    r = 2**(a-1)
    run = Run(h, a*h+b)
    labels = iter(range(r))
    roots = run.forest(a-1, lambda: run.row(16*h, next(labels)))
    if b:
        aux = run.row(16*h, r)
        run.child[run.stem(roots[0], h-b)[-1]].append(aux)
    run.roots = set(roots)
    winners = []
    for _ in range(3*(r+bool(b))):
        assert set(roots) == run.roots and len(roots) == a, (a,h,b,_,roots,run.roots)
        stems = [run.stem(v, h) for v in roots]
        w, s, y = stems[0], stems[1], stems[-1]
        winners.append(run.stream[w[-1]])
        if b:
            aux = run.child[w[h-b-1]][1]
            order = (s[:h-b]+y[:b]+w+y[b:]+s[h-b:]
                     +sum(stems[2:-1], [])+run.stem(aux, b))
        else:
            order = sum(stems, [])
        gone = run.query(order)
        assert len(gone) == (2 if b else 1)*h and gone[-1] == w[-1]
        if b:
            run.child[y[-1]].reverse()  # Main stem first, auxiliary tail second.
        roots = run.child[w[-1]][::-1]
    period = r+bool(b)
    assert len(set(winners[:period])) == period
    assert winners == winners[:period]*3
    return run.calls


def tower(k, d, heavy_index):
    b = (d-1)*(k-1)
    s = 2**b
    R = 2**(k-1)
    run = Run(1, k)
    virtual = iter(range(R))
    labels = iter(range((R-1)*s))

    def unit():
        i = next(virtual)
        if i == heavy_index:
            return run.row(100*s, -1)
        return run.tree(b, lambda: run.row(12, next(labels)))

    outer = run.forest(k-1, unit)
    run.roots = set(outer)
    seen = Counter()
    for _ in range(2*s*R):
        assert set(outer) == run.roots and len(outer) == k
        v = outer[0]
        label = run.stream[v]
        seen[label] += 1
        assert run.query(outer) == [v]
        children = run.child[v][::-1]
        outer = children[:k-1]
        inner = children[k-1:]
        if label != -1:
            for _ in range(d-1):
                assert not run.query(inner[-k:])
                inner = inner[:-k+1]
        assert len(inner) == 1
        outer.extend(inner)
    assert seen.pop(-1) == 2*s
    assert len(seen) == (R-1)*s and set(seen.values()) == {2}
    return run.calls


if __name__ == '__main__':
    tests = [remainder(a, h, b) for a in range(4, 9)
             for h in range(1, 9) for b in range(h)]
    heavy = [tower(k, d, i) for k, d in [(3, 3), (4, 2), (5, 2), (4, 3)]
             for i in [0, 1, 2**(k-1)-1]]
    print(f"Checked {sum(tests)} queries in {len(tests)} remainder cases")
    print(f"Checked {sum(heavy)} queries in {len(heavy)} two-level cases")
