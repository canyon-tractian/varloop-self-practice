import collections

SPEC = '''range_chmin_xor_mode_batch_offline(a, updates, queries, k)

Given a list a of n integers, a list updates of inclusive 0-based range chmin updates (l, r, v), and a list queries of inclusive 0-based ranges (l, r). Apply updates in the given order: for each i in [l, r], set a[i] = min(a[i], v). For each query, take the current subarray a[l:r+1], find the maximum frequency f of any value in that subarray (ties do not affect f), compute residue f % k, and return the xor of all residues. k is a positive integer.

Limits: n, len(updates), and len(queries) are at most 30000; k is at most 1000000; all values are integers. Return an integer. Empty query lists return 0.

Worked example: a = [5, 5, 7, 9], updates = [(0, 3, 6)], queries = [(0, 3), (0, 1)], k = 3. After the update, a = [5, 5, 6, 6]. Query (0, 3) has maximum frequency 2, residue 2. Query (0, 1) has maximum frequency 2, residue 2. The answer is 2 ^ 2 = 0.'''

ENTRY = "range_chmin_xor_mode_batch_offline"

def brute(a, updates, queries, k):
    arr = list(a)
    for l, r, v in updates:
        for i in range(l, r + 1):
            if v < arr[i]:
                arr[i] = v
    ans = 0
    for l, r in queries:
        sub = arr[l:r + 1]
        if not sub:
            continue
        freq = collections.Counter(sub)
        f = max(freq.values())
        ans ^= f % k
    return ans

def gen_small(rng):
    cases = [
        ([], [], [], 1),
        ([7], [], [(0, 0)], 1),
        ([7], [], [(0, 0)], 5),
        ([1, 1, 2], [], [(0, 2)], 2),
        ([1, 2, 3], [], [(0, 2)], 3),
        ([9, 9, 9, 9], [], [(0, 3)], 4),
        ([3, 3, 4, 4], [], [(0, 3)], 2),
        ([5, 5, 7, 9], [(0, 3, 6)], [(0, 3), (0, 1)], 3),
        ([10, 20, 30], [(0, 2, 15)], [(0, 2)], 7),
        ([1, 2, 3, 4], [(1, 2, 100)], [(0, 3)], 5),
        ([8, 8, 8, 1], [(0, 2, 2)], [(0, 3)], 3),
        ([2, 2, 2, 2, 2], [(0, 4, 1)], [(0, 4)], 5),
        ([4, 4, 4, 4, 4], [(0, 4, 4)], [(0, 4)], 4),
        ([1, 2, 3, 4, 5], [(0, 4, 10)], [(0, 4)], 6),
        ([6, 6, 6, 6, 6, 6], [(0, 5, 3)], [(0, 5)], 2),
        ([1, 1, 1, 2, 2, 3], [(0, 5, 2)], [(0, 5)], 3),
        ([7, 7, 7, 7, 7, 7, 7], [(0, 6, 8)], [(0, 6)], 7),
        ([2, 2, 2, 2, 2, 2, 2, 2], [(0, 7, 3)], [(0, 7)], 8),
        ([5, 5, 5, 5, 5, 5, 5, 5, 5, 5], [(0, 9, 6)], [(0, 9)], 10),
        ([3, 1, 3, 1, 3], [(0, 4, 2)], [(0, 4), (0, 2)], 3),
        ([1, 2, 2, 1, 2], [(0, 4, 1)], [(0, 4)], 2),
        ([9, 8, 7, 6, 5, 4], [(0, 5, 5)], [(0, 5), (2, 5)], 4),
        ([1, 1, 2, 2, 3, 3], [(0, 5, 2)], [(0, 5)], 3),
        ([4, 4, 4, 4, 4, 4, 4, 4], [(0, 7, 5)], [(0, 7)], 8),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        a = [rng.randint(0, 5) for _ in range(n)]
        updates = []
        for _ in range(rng.randint(0, 4)):
            if n == 0:
                break
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            updates.append((l, r, rng.randint(0, 6)))
        queries = []
        for _ in range(rng.randint(0, 4)):
            if n == 0:
                break
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            queries.append((l, r))
        k = rng.randint(1, 6)
        cases.append((a, updates, queries, k))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 30000
        a = [rng.randint(0, 999) for _ in range(n)]
        updates = []
        for _ in range(30000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            updates.append((l, r, rng.randint(0, 999)))
        queries = []
        for _ in range(30000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            queries.append((l, r))
        cases.append((a, updates, queries, 1000000))
    return cases
