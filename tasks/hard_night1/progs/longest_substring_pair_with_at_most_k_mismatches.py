import random

SPEC = '''
Task: longest_substring_pair_with_at_most_k_mismatches(s, t, k)

Given two strings s and t and an integer k, find the maximum length of a pair of substrings that can be made to match with at most k edit mismatches under optimal alignment.

Definitions:
- A substring is a contiguous block of characters from a string.
- A pair is a substring a of s together with a substring b of t.
- Let d(a, b) be the Levenshtein edit distance between a and b, where insertion, deletion, and substitution each cost 1.
- A pair is k-matchable when d(a, b) <= k.
- The length of a pair is min(len(a), len(b)).
- Return the maximum pair length over all k-matchable pairs. The empty pair has length 0.

Rules:
- s and t contain only lowercase ASCII letters.
- 0 <= len(s), len(t) <= 200000.
- 0 <= k <= 1000.
- The solution must handle the largest sizes in about a second.
- Return an integer.

Worked example:
longest_substring_pair_with_at_most_k_mismatches("abc", "abd", 1) == 3
Explanation: take a = "abc" and b = "abd"; d(a, b) = 1 <= 1, and min(len(a), len(b)) = 3.
'''

ENTRY = "longest_substring_pair_with_at_most_k_mismatches"

def brute(s, t, k):
    best = 0
    n = len(s)
    m = len(t)
    for i in range(n + 1):
        for j in range(i + 1, n + 1):
            a = s[i:j]
            la = len(a)
            for p in range(m + 1):
                for q in range(p + 1, m + 1):
                    b = t[p:q]
                    lb = len(b)
                    dp = [[0] * (lb + 1) for _ in range(la + 1)]
                    for x in range(la + 1):
                        dp[x][0] = x
                    for y in range(lb + 1):
                        dp[0][y] = y
                    for x in range(1, la + 1):
                        ca = a[x - 1]
                        for y in range(1, lb + 1):
                            cost = 0 if ca == b[y - 1] else 1
                            dp[x][y] = min(
                                dp[x - 1][y] + 1,
                                dp[x][y - 1] + 1,
                                dp[x - 1][y - 1] + cost,
                            )
                    if dp[la][lb] <= k:
                        cand = min(la, lb)
                        if cand > best:
                            best = cand
    return best

def gen_small(rng):
    return [
        ("", "", 0),
        ("", "", 5),
        ("", "abc", 0),
        ("", "abc", 3),
        ("", "abc", 4),
        ("abc", "", 0),
        ("abc", "", 2),
        ("abc", "", 3),
        ("a", "a", 0),
        ("a", "b", 0),
        ("a", "b", 1),
        ("a", "b", 2),
        ("ab", "ab", 0),
        ("ab", "ba", 0),
        ("ab", "ba", 1),
        ("ab", "ba", 2),
        ("abc", "abd", 0),
        ("abc", "abd", 1),
        ("abc", "abd", 2),
        ("aa", "aa", 0),
        ("aa", "aa", 1),
        ("aa", "ab", 1),
        ("aa", "ab", 2),
        ("abc", "abc", 0),
        ("abc", "abc", 5),
        ("abc", "xyz", 0),
        ("abc", "xyz", 3),
        ("abc", "xyz", 4),
        ("abcabc", "abc", 0),
        ("abcabc", "abc", 1),
    ]

def gen_large(rng):
    return [
        (
            "".join(rng.choice("ab") for _ in range(200000)),
            "".join(rng.choice("ab") for _ in range(200000)),
            0,
        ),
        (
            "".join(rng.choice("ab") for _ in range(200000)),
            "".join(rng.choice("ab") for _ in range(200000)),
            1,
        ),
        (
            "".join(rng.choice("abc") for _ in range(200000)),
            "".join(rng.choice("abc") for _ in range(200000)),
            3,
        ),
    ]
