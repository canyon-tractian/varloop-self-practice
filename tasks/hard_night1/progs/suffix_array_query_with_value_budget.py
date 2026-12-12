import random

SPEC = '''
suffix_array_query_with_value_budget(s, val, queries)

Given string s of length n over lowercase letters, integer array val of length n with 0 <= val[i] <= 10^9, and queries list of tuples (l, r, p, B). For query (l, r, p, B), consider positions i with l <= i <= r. Let m = n - i. Let LCP(i, l) be the length of the common prefix of s[i:] and s[l:]. Up to B substitutions may be made in s[i:], only within the first m characters, to increase the common prefix with s[l:]. The largest achievable common prefix length is min(m, LCP(i, l) + B). Position i is accepted iff min(m, LCP(i, l) + B) >= p. Return a list of length len(queries); the j-th element is the minimum val[i] over accepted i, or -1 if there is no accepted position.

Constraints: 0 <= n <= 100000; 0 <= len(queries) <= 5000; 0 <= l <= r < n; 0 <= p <= n; 0 <= B <= 10; len(val) == n. The largest allowed inputs must be handled in about a second.

Example: s="ababa", val=[7, 2, 9, 1, 4], queries=[(0, 4, 2, 1)] returns [7].
'''

ENTRY = "suffix_array_query_with_value_budget"


def brute(s, val, queries):
    def lcp_len(a, b):
        k = 0
        while k < len(a) and k < len(b) and a[k] == b[k]:
            k += 1
        return k

    n = len(s)
    out = []
    for l, r, p, B in queries:
        best = None
        for i in range(l, r + 1):
            m = n - i
            lc = lcp_len(s[i:], s[l:])
            if min(m, lc + B) >= p:
                vi = val[i]
                if best is None or vi < best:
                    best = vi
        out.append(-1 if best is None else best)
    return out


def gen_small(rng):
    cases = [
        ("", [], []),
        ("a", [5], [(0, 0, 0, 0)]),
        ("a", [5], [(0, 0, 1, 0)]),
        ("a", [5], [(0, 0, 2, 0)]),
        ("aa", [3, 4], [(0, 1, 2, 0)]),
        ("ab", [1, 2], [(0, 1, 1, 0)]),
        ("ab", [1, 2], [(0, 1, 1, 1)]),
        ("ab", [1, 2], [(0, 1, 2, 1)]),
        ("ab", [1, 2], [(0, 1, 1, 5)]),
        ("aa", [9, 8], [(0, 1, 1, 0)]),
        ("aa", [5, 5], [(0, 1, 1, 0)]),
        ("abc", [10 ** 9, 0, 10 ** 9], [(0, 2, 3, 0)]),
        ("abc", [10 ** 9, 0, 10 ** 9], [(0, 2, 1, 0)]),
        ("ababa", [7, 2, 9, 1, 4], [(0, 4, 2, 1)]),
        ("ababa", [7, 2, 9, 1, 4], [(0, 4, 3, 0)]),
        ("aaaa", [4, 3, 2, 1], [(0, 3, 4, 0)]),
        ("aaaa", [4, 3, 2, 1], [(0, 3, 2, 0)]),
        ("aaaa", [4, 3, 2, 1], [(0, 3, 3, 1)]),
        ("abc", [1, 2, 3], [(0, 2, 0, 0)]),
        ("abc", [1, 2, 3], [(0, 2, 1, 0)]),
        ("abc", [1, 2, 3], [(0, 2, 1, 1)]),
        ("abc", [1, 2, 3], [(0, 2, 2, 1)]),
    ]
    while len(cases) < 28:
        n = rng.randint(0, 6)
        if n == 0:
            cases.append(("", [], []))
            continue
        s = "".join(rng.choice("abc") for _ in range(n))
        val = [rng.randint(0, 20) for _ in range(n)]
        q = rng.randint(0, 4)
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            p = rng.randint(0, n)
            B = rng.randint(0, 2)
            queries.append((l, r, p, B))
        cases.append((s, val, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        s = "".join(rng.choice("abcd") for _ in range(n))
        val = [rng.randint(0, 10 ** 9) for _ in range(n)]
        q = 5000
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            p = rng.randint(0, 100)
            B = rng.randint(0, 10)
            queries.append((l, r, p, B))
        cases.append((s, val, queries))
    return cases
