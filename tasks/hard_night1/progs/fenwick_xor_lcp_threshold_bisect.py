SPEC = '''
fenwick_xor_lcp_threshold_bisect(s, queries, k)

s is a binary string of length n (0 <= n <= 200000), made only of '0' and '1'.
queries is a list of integers p with 1 <= p <= n; it may be empty. Its length m is at most 200000.
k is an integer with 0 <= k <= n.

For a query p, consider the cut boundaries i = 1, ..., p - 1 inside s[:p].
For each boundary i:
  left_i = s[:i]
  right_i = s[p - i:p]
  l_i = length of the longest common prefix of left_i and right_i
  x_i = xor of the first i bits of s, as an integer 0 or 1
  boundary i is deleted iff l_i >= x_i + 1; otherwise it remains.

Let rem(p) be the number of boundaries i in 1..p-1 that remain.
Return a list of booleans, one for each p in queries, where the entry is True iff rem(p) >= k.

Limits: n <= 200000, m <= 200000, 0 <= k <= n. The solution must handle the largest sizes in about a second.

Worked example:
fenwick_xor_lcp_threshold_bisect("101", [3], 2) returns [True]
fenwick_xor_lcp_threshold_bisect("101", [3], 3) returns [False]
'''

ENTRY = "fenwick_xor_lcp_threshold_bisect"

def brute(s, queries, k):
    n = len(s)
    pref = [0] * (n + 1)
    for i, ch in enumerate(s, start=1):
        pref[i] = pref[i - 1] ^ (1 if ch == '1' else 0)

    def lcp(a, b):
        i = 0
        while i < len(a) and i < len(b) and a[i] == b[i]:
            i += 1
        return i

    out = []
    for p in queries:
        rem = 0
        for i in range(1, p):
            left = s[:i]
            right = s[p - i:p]
            l = lcp(left, right)
            x = pref[i]
            if not (l >= x + 1):
                rem += 1
        out.append(rem >= k)
    return out

def gen_small(rng):
    return [
        ("", [], 0),
        ("0", [1], 0),
        ("0", [1], 1),
        ("1", [1], 0),
        ("1", [1], 1),
        ("01", [2], 0),
        ("01", [2], 1),
        ("01", [2], 2),
        ("11", [2], 1),
        ("11", [2], 2),
        ("10", [2], 1),
        ("00", [2], 0),
        ("00", [2], 1),
        ("101", [3], 1),
        ("101", [3], 2),
        ("101", [3], 3),
        ("010", [3], 1),
        ("010", [3], 2),
        ("110", [3], 1),
        ("110", [3], 2),
        ("111", [3], 1),
        ("111", [3], 2),
        ("001", [3], 1),
        ("001", [3], 2),
        ("0101", [4], 1),
        ("0101", [4], 2),
        ("0101", [4], 3),
        ("0011", [4], 1),
        ("0011", [4], 3),
        ("101", [1, 2, 3], 1),
        ("010", [2, 3], 1),
        ("001", [2, 3], 1),
        ("111", [2, 3], 1),
    ]

def gen_large(rng):
    s1 = ''.join(rng.choice('01') for _ in range(200000))
    s2 = ''.join(rng.choice('01') for _ in range(200000))
    s3 = ''.join(rng.choice('01') for _ in range(200000))
    return [
        (s1, [200000], 100000),
        (s2, [200000, 150000], 150000),
        (s3, [200000], 199999),
    ]
