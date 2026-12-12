import string
from collections import Counter

SPEC = '''Given two strings s and t over the lowercase English alphabet, an integer k, and an integer m, count the number of starting indices i in s such that the length-k window s[i:i+k] can be made to have the same character multiset as some length-k window t[j:j+k] of t by replacing at most m characters. For two multisets A and B of equal size, the substitution distance is sum_c max(0, count_A(c) - count_B(c)), equivalently half the sum of absolute differences of character counts. Return the number of i in [0, len(s) - k] for which there exists j in [0, len(t) - k] with distance(s[i:i+k], t[j:j+k]) <= m. Input limits: len(s), len(t) <= 20000; 1 <= k <= min(len(s), len(t)); 0 <= m <= min(k, 3); alphabet is lowercase letters. The largest inputs must be solved in about a second. Worked example: rolling_hash_bounds_count_equal_windows("aaaa", "ab", 2, 1) returns 3. The three length-2 windows of s are "aa", "aa", "aa"; t has one length-2 window "ab"; one substitution (one a to b) makes "aa" match "ab", so all three i values count.'''

ENTRY = "rolling_hash_bounds_count_equal_windows"

def brute(s, t, k, m):
    if k < 1 or m < 0:
        return 0
    if k > len(s) or k > len(t):
        return 0

    def distance(a, b):
        ca = Counter(a)
        cb = Counter(b)
        return sum(abs(ca[c] - cb[c]) for c in set(ca) | set(cb)) // 2

    t_windows = [t[j:j + k] for j in range(len(t) - k + 1)]
    answer = 0
    for i in range(len(s) - k + 1):
        w = s[i:i + k]
        if any(distance(w, u) <= m for u in t_windows):
            answer += 1
    return answer

def gen_small(rng):
    return [
        ("a", "a", 1, 0),
        ("a", "a", 1, 1),
        ("a", "b", 1, 0),
        ("a", "b", 1, 1),
        ("ab", "ab", 2, 0),
        ("ab", "ba", 2, 0),
        ("ab", "ba", 2, 1),
        ("ab", "ac", 2, 1),
        ("ab", "ac", 2, 0),
        ("aa", "aa", 2, 0),
        ("aa", "aa", 2, 1),
        ("aa", "bb", 2, 1),
        ("aa", "bb", 2, 2),
        ("aa", "bb", 2, 0),
        ("abc", "abc", 3, 0),
        ("abc", "acb", 3, 0),
        ("abc", "abd", 3, 1),
        ("abc", "abd", 3, 0),
        ("aab", "aba", 3, 0),
        ("aab", "abb", 3, 1),
        ("aab", "abb", 3, 0),
        ("abca", "abc", 2, 1),
        ("aaaa", "ab", 2, 1),
        ("aaaa", "bc", 2, 1),
        ("aaaa", "bc", 2, 2),
        ("abca", "ab", 2, 1),
        ("abca", "bc", 2, 1),
        ("abca", "ca", 2, 1),
        ("abc", "abc", 1, 0),
        ("abc", "abc", 1, 1),
    ]

def gen_large(rng):
    alphabet = string.ascii_lowercase

    def rand_str(n):
        return ''.join(rng.choice(alphabet) for _ in range(n))

    return [
        (rand_str(20000), rand_str(20000), 40, 2),
        (rand_str(20000), rand_str(20000), 40, 3),
        (rand_str(20000), rand_str(20000), 40, 1),
    ]
