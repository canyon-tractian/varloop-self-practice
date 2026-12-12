import random

SPEC = '''noncrossing_xor_pair_count(a, p, targets)

Count index-ordered pairs (i, j), 0 <= i < j < n, where n = len(a), such that:
1. (a[i] XOR a[j]) is in set(targets); and
2. the transposed matching is noncrossing under p.

Noncrossing rule: let x = p[i], y = p[j], lo = min(x, y), hi = max(x, y). For every k with i < k < j, p[k] is NOT strictly between lo and hi.

Input rules:
- a is a list of n nonnegative integers, each < 2^20.
- p is a list of n integers, a permutation of 0..n-1.
- targets is a list of nonnegative integers, each < 2^20.
- 0 <= n <= 40000 and len(targets) <= 100.
- Return one integer: the number of qualifying pairs.

Worked example:
noncrossing_xor_pair_count([1, 2, 3], [0, 1, 2], [3])
Pairs: (0, 1) has xor 1 ^ 2 = 3 and no k between 0 and 1, so it qualifies. (0, 2) has xor 2, not in targets. (1, 2) has xor 1, not in targets. Return 1.
'''

ENTRY = "noncrossing_xor_pair_count"

def brute(a, p, targets):
    n = len(a)
    T = set(targets)
    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            if (a[i] ^ a[j]) not in T:
                continue
            x = p[i]
            y = p[j]
            lo = min(x, y)
            hi = max(x, y)
            ok = True
            for k in range(i + 1, j):
                pk = p[k]
                if lo < pk < hi:
                    ok = False
                    break
            if ok:
                count += 1
    return count

def gen_small(rng):
    tuples = [
        ([], [], []),
        ([5], [0], [5]),
        ([1, 2], [0, 1], [3]),
        ([1, 2], [1, 0], [3]),
        ([0, 0], [0, 1], [0]),
        ([7, 7, 7], [0, 1, 2], [0]),
        ([1, 2, 3], [0, 2, 1], [1, 2, 3]),
        ([5, 5, 5, 5], [3, 2, 1, 0], [0]),
        ([1, 2, 3, 4], [2, 0, 3, 1], [1, 2, 3, 4, 7]),
        ([9, 8, 7, 6, 5], [4, 3, 2, 1, 0], [1, 2, 3, 4, 5, 6, 7, 8, 9]),
        ([1, 2, 3, 4, 5, 6], [0, 5, 4, 3, 2, 1], [1, 3, 5]),
        ([2, 3, 1], [2, 0, 1], [1, 2, 3]),
        ([4, 4, 1, 1], [1, 0, 3, 2], [0, 5]),
        ([8, 1, 8, 1], [3, 2, 1, 0], [9]),
        ([3, 1, 4, 1, 5], [2, 4, 0, 3, 1], [2, 4, 6]),
        ([6, 6, 6, 6, 6], [5, 4, 3, 2, 1], [0]),
    ]
    for _ in range(40):
        n = rng.randint(0, 6)
        a = [rng.randint(0, 15) for _ in range(n)]
        p = list(range(n))
        rng.shuffle(p)
        targets = [rng.randint(0, 15) for _ in range(rng.randint(0, 4))]
        tuples.append((a, p, targets))
    return tuples[:40]

def gen_large(rng):
    result = []
    for _ in range(3):
        n = 40000
        a = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        p = list(range(n))
        rng.shuffle(p)
        targets = [rng.randint(0, (1 << 20) - 1) for _ in range(80)]
        result.append((a, p, targets))
    return result
