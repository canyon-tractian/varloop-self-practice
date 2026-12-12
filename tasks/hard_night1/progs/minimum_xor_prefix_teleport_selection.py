SPEC = '''
minimum_xor_prefix_teleport_selection(a, t)

You are given two lists of integers, a and t, each of length n.
Choose a subset S of indices 0 <= i < n to teleport. Teleporting index i moves a[i] to the end of the sequence, preserving the relative order of teleported elements and the relative order of non-teleported elements.

Let b be the transformed sequence:
    b = [a[i] for i in range(n) if i not in S] + [a[i] for i in range(n) if i in S]

For every prefix length p from 1 to n, let pref_p be the XOR of b[0:p].
The choice S is valid iff pref_p == t[p - 1] for every p from 1 to n.

The cost of S is the XOR of a[i] for all i in S.
Return the minimum cost over all valid S. If no S is valid, return -1.

Limits:
    0 <= n <= 200000
    0 <= a[i], t[i] < 2^20
    The solution must handle the largest sizes in about a second.

Worked example:
    a = [1, 2]
    t = [2, 3]
    Choosing S = {0} gives b = [2, 1].
    pref_1 = 2, pref_2 = 2 ^ 1 = 3, matching t.
    cost = a[0] = 1.
    Return 1.
'''

ENTRY = "minimum_xor_prefix_teleport_selection"

def brute(a, t):
    n = len(a)
    if len(t) != n:
        return -1
    best = None
    for mask in range(1 << n):
        b = []
        cost = 0
        for i in range(n):
            if not ((mask >> i) & 1):
                b.append(a[i])
        for i in range(n):
            if (mask >> i) & 1:
                b.append(a[i])
                cost ^= a[i]
        acc = 0
        ok = True
        for i in range(n):
            acc ^= b[i]
            if acc != t[i]:
                ok = False
                break
        if ok:
            if best is None or cost < best:
                best = cost
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        ([], []),
        ([0], [0]),
        ([2 ** 20 - 1], [2 ** 20 - 1]),
        ([2 ** 20 - 1], [0]),
        ([1, 2], [2, 3]),
        ([1, 2], [1, 3]),
        ([1, 2, 3], [1, 3, 0]),
        ([4, 4], [4, 0]),
        ([7, 7, 7], [7, 0, 7]),
        ([1, 2, 3, 4], [1, 3, 0, 4]),
        ([5, 5, 5, 5], [5, 0, 5, 0]),
        ([9, 9, 9], [9, 0, 9]),
        ([1, 2, 3, 4, 5], [1, 3, 0, 4, 1]),
        ([2, 3, 1], [2, 1, 0]),
        ([1, 1, 2], [1, 0, 2]),
        ([3, 1, 2], [3, 2, 0]),
    ]
    for _ in range(12):
        n = rng.randint(0, 7)
        a = [rng.randint(0, 15) for _ in range(n)]
        t = [rng.randint(0, 15) for _ in range(n)]
        cases.append((a, t))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        a = [rng.randint(0, 2 ** 20 - 1) for _ in range(n)]
        mark = [False] * n
        teleport = []
        for i in range(n):
            if rng.random() < 0.5:
                mark[i] = True
                teleport.append(i)
        b = [a[i] for i in range(n) if not mark[i]] + [a[i] for i in teleport]
        t = []
        acc = 0
        for x in b:
            acc ^= x
            t.append(acc)
        cases.append((a, t))
    return cases
