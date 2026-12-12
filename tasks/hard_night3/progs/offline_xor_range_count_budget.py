import random
import itertools

SPEC = '''
offline_xor_range_count_budget(n, a, queries, budget)

You are given an array a of length n and m range queries. Each query is a tuple
(l, r, x, k), where 0 <= l <= r < n, and it asks how many indices i in [l, r]
satisfy (a[i] XOR x) < k.

You may perform at most budget offline updates. An update changes one array
element to a sentinel value that is never counted by any query. After the
updates, answer every query. Choose the updates to minimize the sum of all
m query answers.

Return one integer: the minimum possible sum of the query answers.

Input limits:
- 0 <= n <= 10000
- 0 <= m <= 10000
- 0 <= budget <= 200 and budget <= n
- 0 <= a[i], x < 2^16
- 0 <= k <= 2^16
- queries are inclusive 0-based ranges l <= r

The solution must handle the largest allowed sizes in about one second.

Worked example:
offline_xor_range_count_budget(3, [1, 2, 3], [(0, 2, 0, 2)], 0) == 1
because only i = 0 satisfies (1 XOR 0) = 1 < 2.
'''

ENTRY = "offline_xor_range_count_budget"

def brute(n, a, queries, budget):
    best = None
    for size in range(0, min(budget, n) + 1):
        for removed in itertools.combinations(range(n), size):
            removed_set = set(removed)
            total = 0
            for l, r, x, k in queries:
                cnt = 0
                for i in range(l, r + 1):
                    if i in removed_set:
                        continue
                    if (a[i] ^ x) < k:
                        cnt += 1
                total += cnt
            if best is None or total < best:
                best = total
    return 0 if best is None else best

def gen_small(rng):
    cases = [
        (0, [], [], 0),
        (1, [5], [(0, 0, 3, 10)], 0),
        (1, [5], [(0, 0, 3, 10)], 1),
        (2, [1, 1], [(0, 1, 0, 2)], 1),
        (2, [1, 1], [(0, 1, 0, 2), (0, 1, 0, 2)], 1),
        (3, [0, 0, 0], [(0, 2, 0, 1)], 2),
        (3, [0, 0, 0], [(0, 2, 0, 1)], 3),
        (2, [7, 7], [(0, 1, 7, 1)], 1),
        (2, [7, 7], [(0, 1, 7, 0)], 1),
        (1, [0], [(0, 0, 0, 1)], 0),
        (1, [0], [(0, 0, 0, 0)], 0),
        (4, [3, 3, 9, 9], [(0, 3, 3, 4)], 2),
        (4, [3, 3, 9, 9], [(0, 3, 3, 4)], 4),
        (5, [0, 1, 2, 3, 4], [(1, 3, 1, 2), (0, 4, 2, 5)], 1),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 5)
        a = [rng.randint(0, 7) for _ in range(n)]
        m = rng.randint(0, 4)
        queries = []
        for _ in range(m):
            if n == 0:
                l = r = 0
            else:
                l = rng.randint(0, n - 1)
                r = rng.randint(0, n - 1)
                if l > r:
                    l, r = r, l
            x = rng.randint(0, 7)
            k = rng.randint(0, 8)
            queries.append((l, r, x, k))
        budget = rng.randint(0, min(2, n))
        cases.append((n, a, queries, budget))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 10000
        m = 10000
        budget = 200
        a = [rng.randint(0, 65535) for _ in range(n)]
        queries = []
        for _ in range(m):
            l = rng.randint(0, n - 1)
            r = rng.randint(0, n - 1)
            if l > r:
                l, r = r, l
            x = rng.randint(0, 65535)
            k = rng.randint(0, 65536)
            queries.append((l, r, x, k))
        cases.append((n, a, queries, budget))
    return cases
