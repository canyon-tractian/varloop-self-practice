import random

SPEC = '''
rolling_lcp_bounded_rank_batch(s, w, queries)

You are given a string s of length n, an integer window size w, and a list of queries.
Each query is a tuple (i, k), where i is a 0-based window start and k is a positive integer.
The window is s[i:i+w]. Consider all substrings of s that start at positions p in [i, i+w-1].
For every pair p < q within the window, compute LCP(s[p:], s[q:]), the length of the common prefix of those two suffixes.
Let C = w*(w-1)//2 be the number of such pair LCPs.
For query (i, k), return the kth smallest LCP value among those C values, using 1-based ranks and ascending order.
If the window is invalid, or k is not in [1, C], return -1 for that query.
Return a list of integers, one per query, in the same order as queries.

Input limits: 0 <= n <= 5000, 1 <= w <= 80, 0 <= len(queries) <= 100, and k is an integer.
The solution must handle the largest sizes in about one second.

Worked example:
rolling_lcp_bounded_rank_batch("aaab", 2, [(0, 1), (0, 2)])
returns [2, -1]
because the only pair is (0, 1), LCP("aaab", "aab") = 2, and k = 2 is out of range.
'''

ENTRY = "rolling_lcp_bounded_rank_batch"

def brute(s, w, queries):
    def lcp(a, b):
        i = 0
        while i < len(a) and i < len(b) and a[i] == b[i]:
            i += 1
        return i

    n = len(s)
    out = []
    for item in queries:
        try:
            i, k = item
        except Exception:
            out.append(-1)
            continue
        if not isinstance(i, int) or not isinstance(k, int):
            out.append(-1)
            continue
        if w < 1 or i < 0 or i + w > n:
            out.append(-1)
            continue
        vals = []
        for p in range(i, i + w):
            sp = s[p:]
            for q in range(p + 1, i + w):
                vals.append(lcp(sp, s[q:]))
        if k < 1 or k > len(vals):
            out.append(-1)
        else:
            vals.sort()
            out.append(vals[k - 1])
    return out

def gen_small(rng):
    tuples = [
        ("", 1, []),
        ("a", 1, [(0, 1)]),
        ("aa", 2, [(0, 1), (0, 2)]),
        ("ab", 2, [(0, 1)]),
        ("aaaa", 4, [(0, 1), (0, 6)]),
        ("abc", 2, [(0, 1), (1, 1)]),
        ("abab", 2, [(0, 1), (1, 1), (2, 1)]),
        ("aaaa", 2, [(0, 1), (1, 1), (2, 1)]),
        ("baab", 3, [(0, 3)]),
        ("aaaa", 3, [(0, 3), (0, 4)]),
    ]
    while len(tuples) < 25:
        n = rng.randint(0, 6)
        if n == 0:
            tuples.append(("", 1, []))
            continue
        w = rng.randint(1, min(n, 4))
        pc = w * (w - 1) // 2
        qs = []
        for _ in range(rng.randint(1, 3)):
            i = rng.randint(0, n - w)
            if pc == 0:
                k = rng.choice([1, 0, -1])
            else:
                k = rng.randint(1, pc + 1)
            qs.append((i, k))
        tuples.append(("".join(rng.choice("ab") for _ in range(n)), w, qs))
    return tuples

def gen_large(rng):
    n = 5000
    w = 80
    pc = w * (w - 1) // 2
    tuples = []
    for _ in range(3):
        s = "".join(rng.choice("ab") for _ in range(n))
        qs = []
        for _ in range(100):
            i = rng.randint(0, n - w)
            k = rng.randint(1, pc)
            qs.append((i, k))
        tuples.append((s, w, qs))
    return tuples
