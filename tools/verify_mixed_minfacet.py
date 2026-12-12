"""Independent whole-graph domination check (finite controls, not a proof)."""
from itertools import combinations, product
from random import Random

def graph(n, edges):
    a = [0] * n
    for u,v in edges:
        a[u] |= 1 << v
        a[v] |= 1 << u
    return a

def minimum(a, target):
    n = len(a)
    ans = n + 1
    def go(eligible, dominated, k):
        nonlocal ans
        if k >= ans:
            return
        if (dominated & target) == target:
            ans = k
            return
        if target & ~dominated:
            reachable = eligible
            todo = eligible
            while todo:
                bit = todo & -todo
                todo -= bit
                reachable |= a[bit.bit_length() - 1]
            if (dominated | reachable) & target != target:
                return
        while eligible:
            bit = eligible & -eligible
            eligible -= bit
            nb = a[bit.bit_length() - 1]
            go(eligible & ~nb, dominated | nb | bit, k + 1)
    go((1 << n) - 1, 0, 0)
    assert ans <= n
    return ans

def check(n, edges, arms):
    base = graph(n, edges)
    x0 = sum((1 << i) for i, lens in enumerate(arms) if 2 not in lens)
    sigma = minimum(base, x0)
    p = sum(map(len, arms))
    E = list(edges)
    N = n
    for root, lengths in enumerate(arms):
        for d in lengths:
            v = root
            for _ in range(d):
                E.append((v, N))
                v = N
                N += 1
    true_mu = minimum(graph(N, E), (1 << N) - 1)
    assert true_mu == p + sigma, (edges, arms, p, sigma, true_mu)
    return true_mu, sigma

cnt = 0
for n in range(1,4):
    complete = list(combinations(range(n), 2))
    for m in range(1 << len(complete)):
        E = [e for j,e in enumerate(complete) if m >> j & 1]
        for arms in product([(2,), (3,), (2,3), (2,2), (3,3)], repeat=n):
            if sum(map(len, arms)) <= 4:
                check(n, E, arms)
                cnt += 1

rng = Random(20261212)
for _ in range(100):
    n = rng.randrange(4, 6)
    E = [e for e in combinations(range(n), 2) if rng.random() < .5]
    arms = [(rng.choice((2,3)),) for _ in range(n)]
    if rng.random() < .5:
        i = rng.randrange(n)
        arms[i] += (rng.choice((2,3)),)
    check(n, E, arms)
    cnt += 1
assert check(3, [(0,1),(1,2)], [(3,),(2,),(3,)]) == (4,1)
print(f"{cnt} whole-graph minimum independent domination controls passed; exact mixed strict-bound witness (mu,sigma)=(4,1).")
