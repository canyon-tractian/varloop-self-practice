```python
import heapq
import string

SPEC = '''minimum_edit_distance_block_substitution(s: str, t: str, B: int) -> int

You are given two strings s and t over lowercase English letters and an integer B (1 <= B <= 3). Compute the minimum cost of transforming s into t.

Cost model:
- substituting one character costs 1;
- inserting one character costs 1;
- deleting one character costs 1;
- copy-block substitution: choose an integer k >= 2 and nonempty strings u and v such that a substring of s is u repeated k times and a substring of t is v repeated k times. Replace the s substring u repeated k times by v repeated k times. The cost is min(k * len(u), B).

The cost of a sequence of operations is the sum of the operation costs. Return the minimum cost.

Limits: |s|, |t| <= 2000, B in {1, 2, 3}. A correct solution must handle the largest inputs in about one second.

Worked example: minimum_edit_distance_block_substitution("aaaa", "cccc", 2) returns 2. One copy-block substitution replaces "aaaa" by "cccc" with cost min(4, 2) = 2, cheaper than four single-character substitutions.
'''

ENTRY = "minimum_edit_distance_block_substitution"


def repeats(s):
    out = []
    n = len(s)
    for u_len in range(1, n + 1):
        for start in range(0, n - u_len + 1):
            u = s[start:start + u_len]
            for k in range(2, n // u_len + 1):
                for i in range(0, n - k * u_len + 1):
                    if s[i:i + k * u_len] == u * k:
                        out.append((i, k, u))
    return out


def operations(cur, t, B):
    n = len(cur)
    for i in range(n):
        for c in string.ascii_lowercase:
            if c != cur[i]:
                yield 1, cur[:i] + c + cur[i + 1:]
    for i in range(n + 1):
        for c in string.ascii_lowercase:
            yield 1, cur[:i] + c + cur[i:]
    for i in range(n):
        yield 1, cur[:i] + cur[i + 1:]
    rc = repeats(cur)
    rt = repeats(t)
    for i, k, u in rc:
        for j, k2, v in rt:
            if k2 != k:
                continue
            cost = min(k * len(u), B)
            yield cost, cur[:i] + v * k + cur[i + k * len(u):]


def brute(s, t, B):
    if s == t:
        return 0
    upper = len(s) + len(t)
    dist = {s: 0}
    pq = [(0, s)]
    while pq:
        d, cur = heapq.heappop(pq)
        if d != dist.get(cur):
            continue
        if cur == t:
            return d
        for cost, ns in operations(cur, t, B):
            nd = d + cost
            if nd > upper:
                continue
            if nd == upper and ns != t:
                continue
            if nd < dist.get(ns, float("inf")):
                dist[ns] = nd
                heapq.heappush(pq, (nd, ns))
    return dist.get(t, float("inf"))


def gen_small(rng):
    edge = [
        ("", "", 1),
        ("", "a", 1),
        ("a", "", 1),
        ("a", "a", 1),
        ("a", "b", 1),
        ("aa", "aa", 1),
        ("aa", "bb", 1),
        ("aa", "bb", 2),
        ("aaaa", "bbbb", 2),
        ("ab", "ba", 1),
        ("abab", "abab", 1),
        ("abab", "baba", 2),
        ("aaa", "bbb", 1),
        ("aaa", "bbb", 2),
        ("aaa", "bbb", 3),
        ("aa", "ab", 1),
        ("ab", "aa", 1),
        ("aaaa", "aaaa", 3),
        ("abc", "abc", 2),
        ("abc", "abd", 1),
        ("abc", "abc", 1),
        ("aa", "aaaa", 1),
        ("aaaa", "aa", 1),
        ("ab", "ab", 3),
        ("ba", "ab", 2),
        ("aa", "aa", 3),
        ("aaa", "aaa", 1),
    ]
    return list(edge)


def gen_large(rng):
    s1 = "".join(rng.choice("ab") for _ in range(2000))
    t1 = "".join(rng.choice("ab") for _ in range(2000))
    s2 = "a" * 1000 + "b" * 1000
