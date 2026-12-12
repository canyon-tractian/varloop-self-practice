import random

SPEC = '''
suffix_automaton_count_distinct_min_k(s: str, k: int) -> int

Let alpha = sorted(set(s)), the alphabet of s in increasing character order, and let m = len(alpha).
For a nonempty substring t of s, define its occurrence array occ(t) as the length-m tuple
occ(t)[i] = number of occurrences of alpha[i] in t.
For symbol i, use key(i) = (occ(t)[i], i). Sort the symbols by key(i). The first k symbols are the min-k symbols; ties are broken by smaller symbol index. The min-k occurrence-array record of t is the tuple of the selected symbol indices, sorted increasingly.
The answer is the number of distinct records over all nonempty substrings of s.
The empty substring is not considered. If s is empty, k must be 0 and the answer is 0. Otherwise 1 <= k <= m.

Input limits: len(s) <= 200000, m <= 3, and 1 <= k <= m for nonempty s. A solution must handle three large cases of size 200000 in about one second total.

Worked example:
suffix_automaton_count_distinct_min_k("ab", 1) == 2
'''

ENTRY = "suffix_automaton_count_distinct_min_k"

def brute(s, k):
    if s == "":
        return 0
    alpha = sorted(set(s))
    m = len(alpha)
    index = {ch: i for i, ch in enumerate(alpha)}
    records = set()
    n = len(s)
    for i in range(n):
        counts = [0] * m
        for j in range(i, n):
            counts[index[s[j]]] += 1
            order = sorted(range(m), key=lambda p: (counts[p], p))
            records.add(tuple(sorted(order[:k])))
    return len(records)

def gen_small(rng):
    return [
        ("", 0),
        ("a", 1),
        ("aa", 1),
        ("aaa", 1),
        ("ab", 1),
        ("ab", 2),
        ("ba", 1),
        ("aab", 1),
        ("aab", 2),
        ("abb", 1),
        ("abb", 2),
        ("aba", 1),
        ("aba", 2),
        ("abc", 1),
        ("abc", 2),
        ("abc", 3),
        ("aac", 1),
        ("aac", 2),
        ("aaab", 1),
        ("aaab", 2),
        ("aabb", 1),
        ("aabb", 2),
        ("abca", 2),
        ("abcab", 2),
        ("abcab", 3),
        ("abcabc", 2),
        ("abcabc", 3),
        ("abcba", 2),
        ("abcba", 3),
        ("aaabbb", 2),
    ]

def gen_large(rng):
    s1 = "a" * 200000
    s2 = "ab" * 100000
    s3 = "abc" * 66666 + "ab"
    return [(s1, 1), (s2, 1), (s3, 2)]
