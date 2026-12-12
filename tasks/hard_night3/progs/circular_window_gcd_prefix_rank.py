import math
import random

SPEC = '''
circular_window_gcd_prefix_rank(a, k, queries)

Given a circular array a of n positive integers and a positive integer k, and a list of circular window queries, report how many prefix values have gcd at most k inside each window.

For each query (s, length), where 0 <= s < n and 1 <= length <= n, form the circular window
    window = [a[(s + j) % n] for j in range(length)].
Consider every prefix of this window: length 1, length 2, ..., length length.
For prefix p, compute
    g_p = gcd(window[0], window[1], ..., window[p - 1]).
Count how many prefix gcd values g_p satisfy g_p <= k.
Return a list of integers, one per query, in the same order as queries.

Limits: 1 <= n <= 200000, 0 <= len(queries) <= 200000, 1 <= a[i] <= 10^9, 1 <= k <= 10^9.
The solution must handle the largest sizes in about a second.

Worked example:
    a = [6, 10, 15]
    k = 5
    queries = [(0, 3), (1, 2)]
For query (0, 3), the window is [6, 10, 15]. Prefix gcds are 6, gcd(6, 10) = 2, gcd(6, 10, 15) = 1.
The prefix gcds at most 5 are 2 and 1, so the answer is 2.
For query (1, 2), the window is [10, 15]. Prefix gcds are 10 and gcd(10, 15) = 5.
The prefix gcds at most 5 are 5 only, so the answer is 1.
Return [2, 1].
'''

ENTRY = "circular_window_gcd_prefix_rank"


def brute(a, k, queries):
    n = len(a)
    out = []
    for s, length in queries:
        window = [a[(s + j) % n] for j in range(length)]
        cur = 0
        count = 0
        for x in window:
            cur = math.gcd(cur, x)
            if cur <= k:
                count += 1
        out.append(count)
    return out


def gen_small(rng):
    cases = [
        ([5], 5, [(0, 1)]),
        ([5], 4, [(0, 1)]),
        ([1, 1, 1], 1, [(0, 3), (1, 2), (2, 1)]),
        ([7, 14, 21], 7, [(0, 3)]),
        ([7, 14, 21], 6, [(0, 3)]),
        ([1000000000], 1, [(0, 1)]),
        ([1000000000], 1000000000, [(0, 1)]),
        ([12, 18, 24, 30], 6, [(0, 4), (1, 3), (2, 2), (3, 1)]),
        ([12, 18, 24, 30], 5, [(0, 4), (1, 3), (2, 2), (3, 1)]),
        ([2, 4, 8, 16], 8, [(0, 4), (1, 3), (2, 2), (3, 1)]),
        ([2, 4, 8, 16], 7, [(0, 4), (1, 3), (2, 2), (3, 1)]),
        ([9, 6, 15], 3, [(0, 3), (1, 2), (2, 2)]),
        ([9, 6, 15], 2, [(0, 3), (1, 2), (2, 2)]),
        ([4, 8, 12, 16, 20], 4, [(0, 5), (2, 4), (4, 2)]),
        ([4, 8, 12, 16, 20], 3, [(0, 5), (2, 4), (4, 2)]),
        ([6, 10, 15], 5, [(0, 3), (1, 2)]),
        ([6, 10, 15], 1, [(0, 3), (1, 2)]),
        ([6, 10, 15], 2, [(0, 3), (1, 2)]),
        ([6, 10, 15], 3, [(0, 3), (1, 2)]),
        ([6, 10, 15], 4, [(0, 3), (1, 2)]),
        ([6, 10, 15], 5, [(0, 3), (1, 2)]),
        ([6, 10, 15], 6, [(0, 3), (1, 2)]),
        ([6, 10, 15], 10, [(0, 3), (1, 2)]),
        ([6, 10, 15], 100, [(0, 3), (1, 2)]),
        ([3, 5, 7, 11, 13], 1, [(0, 5), (2, 3), (4, 2)]),
        ([3, 5, 7, 11, 13], 100, [(0, 5), (2, 3), (4, 2)]),
        ([8, 12, 20, 30], 10, []),
        ([8, 12, 20, 30], 1, []),
    ]
    for _ in range(25):
        n = rng.randint(1, 6)
        a = [rng.randint(1, 30) for _ in range(n)]
        k = rng.randint(1, 30)
        queries = []
        for _ in range(rng.randint(0, 5)):
            s = rng.randrange(n)
            length = rng.randint(1, n)
            queries.append((s, length))
        cases.append((a, k, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        a = [rng.randint(1, 10 ** 9) for _ in range(n)]
        k = rng.randint(1, 10 ** 9)
        queries = [(rng.randrange(n), rng.randint(1, n)) for _ in range(200000)]
        cases.append((a, k, queries))
    return cases
