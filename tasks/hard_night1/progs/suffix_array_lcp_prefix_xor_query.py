SPEC = '''
suffix_array_lcp_prefix_xor_query(s, queries)

Given a string s over lowercase English letters and a list of queries, return a list of booleans with the same length as queries.

Each query is a tuple (i, j, k, limit), where 0 <= i, j, k < len(s) and 0 <= limit <= 10^9. Let lcp(a, b) be the length of the common prefix of strings a and b. For query (i, j, k, limit), compute

    x = lcp(s[i:], s[j:]) ^ lcp(s[j:], s[k:]) ^ lcp(s[k:], s[i:])

using bitwise XOR, and append True to the result exactly when x < limit; otherwise append False.

Rules:
- s may be empty; then queries must be empty.
- Equal indices are allowed. lcp(s[i:], s[i:]) = len(s) - i.
- The XOR is of the three pairwise matched-prefix lengths, not of the suffix lengths.
- Input limits: len(s) <= 50000, len(queries) <= 5000, 0 <= limit <= 10^9.
- The solution must handle the largest sizes in about a second.

Worked example:
    s = "banana"
    queries = [(0, 3, 5, 2), (0, 1, 2, 0)]
    returns [True, False]

    Explanation: lcp(s[0:], s[3:]) = 0, lcp(s[3:], s[5:]) = 1, lcp(s[5:], s[0:]) = 0, so 0 ^ 1 ^ 0 = 1 < 2.
    For the second query, all three pairwise LCPs are 0, so 0 ^ 0 ^ 0 = 0, which is not < 0.
'''

ENTRY = "suffix_array_lcp_prefix_xor_query"

def brute(s, queries):
    def lcp(a, b):
        n = min(len(a), len(b))
        p = 0
        while p < n and a[p] == b[p]:
            p += 1
        return p

    out = []
    for q in queries:
        i, j, k, limit = q
        x = lcp(s[i:], s[j:]) ^ lcp(s[j:], s[k:]) ^ lcp(s[k:], s[i:])
        out.append(x < limit)
    return out

def gen_small(rng):
    edge = [
        ("", []),
        ("a", [(0, 0, 0, 0)]),
        ("a", [(0, 0, 0, 2)]),
        ("aa", [(0, 1, 0, 3)]),
        ("ab", [(0, 1, 0, 1)]),
        ("ab", [(0, 1, 1, 0)]),
        ("abc", [(0, 1, 2, 0)]),
        ("abc", [(0, 0, 0, 3)]),
        ("aaaa", [(0, 1, 2, 2)]),
        ("abab", [(0, 2, 1, 2)]),
        ("ba", [(0, 1, 0, 0)]),
        ("ab", [(0, 1, 0, 1)]),
    ]
    out = list(edge)
    while len(out) < 32:
        n = rng.randint(0, 5)
        s = "".join(rng.choice("ab") for _ in range(n))
        queries = []
        if n:
            for _ in range(rng.randint(0, 3)):
                i, j, k = rng.randrange(n), rng.randrange(n), rng.randrange(n)
                limit = rng.randint(0, 6)
                queries.append((i, j, k, limit))
        out.append((s, queries))
    return out

def gen_large(rng):
    def make_queries(n, count):
        qs = []
        for _ in range(count):
            i, j, k = rng.randrange(n), rng.randrange(n), rng.randrange(n)
            limit = rng.randint(0, 20)
            qs.append((i, j, k, limit))
        return qs

    s1 = "a" * 50000
    s2 = "".join(rng.choice("ab") for _ in range(50000))
    s3 = "ab" * 25000
    return [
        (s1, make_queries(50000, 5000)),
        (s2, make_queries(50000, 5000)),
        (s3, make_queries(50000, 5000)),
    ]
