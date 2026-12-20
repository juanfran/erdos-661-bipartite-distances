"""Finite diagnostics for Bipartite distinct distances in the plane.

Python 3.10+ standard library. Run without -O. These checks do not prove
asymptotic assertions or validate external results.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random


def exponents():
    # Bound exponents in the five terms of the sparse-grid incidence sum.
    # All decimal power exponents used in this function are exact rationals.
    n_min, cells, k_min, gap = Q(2), Q('1.42'), Q('0.99'), Q('0.48')
    terms = [
        (max(cells-k_min/2, cells/2)-1)/2,
        (max(2*cells-k_min, cells)-1-k_min)/3,
        -k_min,
        max(2*cells-1-n_min, cells-1-gap),
        -gap,
    ]
    assert max(terms) == Q('-0.0375')
    assert Q('1.40')+gap < n_min
    assert Q('1.35')*Q('1.01') < Q('1.40')
    assert Q('0.1')/4 > Q('0.01')
    assert Q('1.8') > cells
    # Cauchy--Schwarz losses and the two-step residual bound
    assert (Q('0.4')-Q('0.04')-Q('0.21'))/2 == Q('0.075')
    assert Q('0.5') - 4*Q('0.07') > Q('0.15')
    assert Q('0.5') - 4*Q('0.03') > Q('0.16')
    print("Sparse-grid exponents:", ", ".join(map(str, terms)))


def sub(x, y):
    return x[0]-y[0], x[1]-y[1]


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def star(x):
    return x[0], -x[1]


def times(x, y):
    return x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0]


def norm2(x):
    return times(x, star(x))[0]


def motion(edge, target, reverse):
    """Orthogonal coefficient and translation, with integer common denominator."""
    x, y = edge
    z, w = target
    a, b = sub(y, x), sub(w, z)
    d = norm2(a)
    if reverse:
        x, a = star(x), star(a)
    c = times(b, star(a))
    t = sub(times((d, 0), z), times(c, x))
    assert norm2(c) == d*d
    assert add(times(c, add(x, a)), t) == times((d, 0), w)
    return c, t, d


def configurations():
    grid = list(product(range(3), repeat=2))
    for all_six in combinations(grid, 6):
        for rest in combinations(all_six[1:], 2):
            u = (all_six[0], *rest)
            yield u, tuple(p for p in all_six if p not in u)
    rng = Random(661)
    for n in (4, 6, 8):
        for _ in range(10):
            v = rng.sample(list(product(range(9), repeat=2)), 2*n)
            yield v[:n], v[n:]
    for m in (3, 4):
        yield ([(2*x, 2*y) for x in range(m) for y in range(m)],
               [(2*x+1, 2*y+1) for x in range(m) for y in range(m)])


def comparisons():
    tested = count = 0
    best = {}
    for u, v in configurations():
        tested += 1
        groups = defaultdict(list)
        for x, y in product(u, v):
            groups[norm2(sub(y, x))].append((x, y))
        d, size = len(groups), len(u)*len(v)
        best[len(u)] = min(best.get(len(u), d), d)
        assert sum(len(g)**2 for g in groups.values()) * d >= size**2
        # The bipartite comparison law on both orders and its squared norm.
        assert sum((2*len(g))**2 * Q(1, 2*size*2*len(g))**2
                   for g in groups.values()) == Q(d, (2*size)**2)
        for group in groups.values():
            for e, f in product(group, repeat=2):
                count += 1
                for rev in (False, True):
                    c, t, den = motion(e, f, rev)
                    cs, ts, dens = motion(e, f[::-1], rev)
                    assert den == dens and add(c, cs) == (0, 0)
                    assert add(t, ts) == times((den, 0), add(*f))
        # Count internal directed comparisons alternatively by rich motions.
        for rev in (False, True):
            tally = Counter()
            for group in groups.values():
                for e, f in product(group, repeat=2):
                    c, t, den = motion(e, f, rev)
                    tally[tuple(Q(x, den) for x in c+t)] += 1
            for key, weight in tally.items():
                def internal(points):
                    return sum(add(times(key[:2], star(x) if rev else x),
                                   key[2:]) in points for x in points)
                assert weight == internal(u)*internal(v)
    print(f"{tested} configurations, {count} in-order comparisons per orientation")
    print("Minimum number of cross lengths in each tested sample:", best)


def graph_tests():
    # Exhaust all 3 x 3 bipartite graphs, with repeated labels. Path sums
    # must recover ordered intermediate labels given the initial label.
    u = [(0, 0), (0, 1), (2, 0)]
    v = [(1, 1), (2, 1), (1, 0)]
    labels = dict(zip(u+v, [1, 2, 1, 1, 3, 2]))
    edges = list(product(u, v))
    for bits in range(1 << len(edges)):
        graph = [e for i, e in enumerate(edges) if bits >> i & 1]
        for x, y in edges:
            triples, witnesses = set(), set()
            for a, b in graph:
                if (x, b) in graph and (a, y) in graph:
                    t = (labels[x]+labels[b], labels[a]+labels[b], labels[a]+labels[y])
                    assert t[0]-t[1]+t[2] == labels[x]+labels[y]
                    triples.add(t)
                    witnesses.add((labels[b], labels[a]))
            assert len(triples) == len(witnesses)
            ds = {(sub(x, a), sub(a, b), sub(b, y)) for a, b in graph}
            assert len(ds) == len(graph)
            assert all(add(add(a, b), c) == sub(x, y) for a, b, c in ds)
    print("512 bipartite graphs checked")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    exponents()
    graph_tests()
    comparisons()
