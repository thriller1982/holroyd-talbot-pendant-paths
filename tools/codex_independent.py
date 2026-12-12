"""Independent finite audit. Python >= 3.10, standard library only, no disk I/O."""
from collections import Counter, defaultdict
from itertools import combinations
from math import comb
from fractions import Fraction


def bits(mask):
    while mask:
        b = mask & -mask
        yield b
        mask ^= b


def independent(adj, allowed, rank=None):
    """Enumerate sets in increasing label order, without using arm structure."""
    if rank is None or rank == 0:
        yield 0
    if rank == 0:
        return
    while allowed:
        if rank is not None and allowed.bit_count() < rank:
            return
        b = allowed & -allowed
        allowed ^= b
        for tail in independent(adj, allowed & ~adj[b], None if rank is None else rank-1):
            yield b | tail


def dominates(adj, s, target):
    for b in bits(s):
        target &= ~adj[b]
    return not target & ~s


def min_facet(adj, ground):
    # Enumerate maximal independent sets as maximal cliques in the complement.
    def visit(candidates, excluded, size):
        if not candidates:
            return len(adj)+1 if excluded else size
        pivot = min(bits(candidates | excluded),
                    key=lambda v: (candidates & (adj[v] | v)).bit_count())
        best = len(adj)+1
        for v in bits(candidates & (adj[pivot] | pivot)):
            keep = ~(adj[v] | v)
            best = min(best, visit(candidates & keep, excluded & keep, size+1))
            candidates ^= v
            excluded |= v
        return best
    return visit(ground, 0, 0)


def check_maximum(layer, stars):
    """Try to beat a known star by a clique in the full intersection graph.
    A greedy partition into classes of mutually disjoint sets bounds a clique.
    """
    cap = max(stars.values())
    incidence = defaultdict(int)
    for i, face in enumerate(layer):
        for v in bits(face):
            incidence[v] |= 1 << i
    nbr = []
    for i, face in enumerate(layer):
        near = 0
        for v in bits(face):
            near |= incidence[v]
        nbr.append(near ^ (1 << i))

    def search(pool, chosen):
        if len(chosen) > cap:
            raise AssertionError([layer[i] for i in chosen])
        if pool.bit_count() + len(chosen) <= cap:
            return
        order, rest, color = [], pool, 0
        while rest:
            color += 1
            same = rest
            while same:
                b = same & -same
                i = b.bit_length()-1
                order.append((color, b, i))
                rest ^= b
                same &= rest & ~nbr[i]
        for c, b, i in reversed(order):
            if c + len(chosen) <= cap:
                return
            pool ^= b
            search(pool & nbr[i], chosen + (i,))
    search((1 << len(layer))-1, ())


def audit(name, profile, missing_edge=False, chain=False):
    n = len(profile)
    adj = {1 << i: 0 for i in range(n)}

    def edge(u, v):
        adj[u] |= v
        adj[v] |= u

    if missing_edge:
        for i, j in combinations(range(n), 2):
            if (i, j) != (0, 1):
                edge(1 << i, 1 << j)
    else:
        for i in range(n-int(chain)):
            edge(1 << i, 1 << ((i+1) % n))
    base = sum(adj)
    x0 = sum(1 << i for i, row in enumerate(profile) if '2' not in row)
    sigma = min(s.bit_count() for s in independent(adj, base) if dominates(adj, s, x0))
    upper = min_facet(adj, x0)
    leaves, private, pools = 0, {}, defaultdict(int)
    for i, row in enumerate(profile):
        for length in row:
            path = [1 << i]
            for _ in range(int(length)):
                v = 1 << len(adj)
                adj[v] = 0
                edge(path[-1], v)
                path.append(v)
            hub, owner, leaf = path[-3:]
            leaves |= leaf
            pools[hub] |= leaf
            if (1 << i) & x0:
                private[1 << i] = (hub, owner, leaf)
    ground = sum(adj)
    p = leaves.bit_count()
    mu = min_facet(adj, ground)
    assert mu == p + sigma
    if missing_edge:
        # Witness reduction: all leaves and base vertices must stay.
        assert n == 6 and mu == 10 and p >= 4
        for v in bits(base | leaves):
            assert all((adj[u] | u) & ~(adj[v] | v) for u in bits(adj[v]))
        clique = base ^ 1
        assert all((clique ^ v) & ~adj[v] == 0 for v in bits(clique))
        assert len(adj) - 4 < 6 * clique.bit_count()
    two = all('3' not in row for row in profile)
    a, d = (1, 1) if all(m.bit_count() == 1 for m in pools.values()) else (5, 6)
    visible = leaves | x0
    print(name, profile, 'p,sigma,upper,mu', p, sigma, upper, mu, flush=True)
    for r in range(1, mu//2+1):
        gap = 2*a*p-d*r
        inside = two or (gap >= 0 and gap**2 >= 5*(d*r)**2)
        layer = list(independent(adj, ground, r))
        stars = Counter(v for s in layer for v in bits(s))
        best = max(stars.values())
        assert best == max(stars[v] for v in bits(leaves))
        for x, (h, b, l) in private.items():
            ims = set()
            for s in layer:
                if s & x:
                    t = s if s & l else ((s ^ x ^ b) | h | l if s & b else (s ^ x) | l)
                    assert t & l and t.bit_count() == r and all(not adj[v] & t for v in bits(t))
                    ims.add(t)
            assert len(ims) == stars[x]
        if r <= 3:
            check_maximum(layer, stars)
        weights = Counter(s & visible for s in layer)
        cond = defaultdict(Counter)
        if inside:
            for q, w in weights.items():
                for v in bits(q):
                    assert weights[q ^ v] >= w
            for v in bits(visible):
                assert sum(val for t, val in weights.items() if t & v) == stars[v]
            orders = {q: sorted(pools, key=lambda h:
                       0 if q & pools[h] == pools[h] else
                       1 if not q & pools[h] and pools[h].bit_count() == 1 else 2)
                      for q in weights}
            for s in layer:
                q = s & visible
                prefix = 0
                for h in orders[q]:
                    cond[q, prefix, h][bool(s & h)] += 1
                    prefix |= s & h
            for (q, _, h), c in cond.items():
                m, y, t = pools[h], c[True], c.total()
                if q & m == m:
                    assert 8*y <= 5*t if two else (2*y+t)**2 <= 5*t*t
                elif not q & m:
                    assert 8*y <= 3*t if two else (3*t-2*y)**2 >= 5*t*t
                else:
                    assert 2*y <= t
        print(' r,inside,faces,star,clique,traces,prefixes', r, inside, len(layer),
              best, best if r <= 3 else '-', len(weights), len(cond), flush=True)


def fair():
    # Condition on how many of the 44 width-four hubs were selected.
    def free(k):
        return sum(comb(44, j)*comb(177-4*j, k-j)
                   for j in range(45) if 0 <= k-j <= 177-4*j)
    yes = free(87)
    no = free(88) + comb(176, 87)
    prob = Fraction(yes, yes+no)
    assert Fraction(1, 2) < prob < Fraction(5, 8)
    print('fair: yes,no,difference,P', yes, no, yes-no, float(prob))


if __name__ == '__main__':
    assert __debug__, 'run without -O'
    fair()
    audit('C4-two', ['2','2','2','222'])
    audit('C3-three', ['3','3','333'])
    audit('C3-round', ['3','3','33'])
    audit('C3-sparse', ['3','3','3'])
    audit('C4-mix', ['23','2','3','3'])
    audit('C4-wide', ['22','23','3','3'])
    audit('C4-sparse', ['3']*4)
    audit('P3-gap', ['3','2','3'], chain=True)
    audit('K6-e-two', ['2','22','2','222','2','22'], True)
    audit('K6-e-three', ['3','3','3','33','33','33'], True)
    audit('K6-e-mix', ['2','23','2','23','3','33'], True)
