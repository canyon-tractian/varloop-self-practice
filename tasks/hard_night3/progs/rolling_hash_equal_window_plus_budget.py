import random

SPEC = '''
rolling_hash_equal_window_plus_budget(s, t, k, base, mod, budget) -> int

Given two strings s and t over lowercase ASCII letters, a window length k, a rolling-hash base and modulus, and an allowance budget.
For every i in [0, len(s) - k] and j in [0, len(t) - k], let w_s = s[i:i + k] and w_t = t[j:j + k].
Define H(w) = sum(ord(w[p]) * base ** (k - 1 - p) for p in range(k)) mod mod.
Define d(w_s, w_t) as the number of positions p in [0, k) where w_s[p] != w_t[p].
Count ordered pairs (i, j) that are accepted when H(w_s) == H(w_t) (a rolling-hash collision counts as equal) OR d(w_s, w_t) <= budget.
Return the number of accepted ordered pairs, not the number of distinct windows.
Rules: k is between 1 and 8; budget is 0 or 1; 0 <= len(s), len(t) <= 200000; mod is between 2 and 2**64; base is between 2 and 1000000000; strings contain only lowercase ASCII letters. If len(s) < k or len(t) < k, return 0.
Input size limits: the largest cases have len(s) and len(t) up to 200000, k up to 8, and budget at most 1; a correct solution must handle all three largest cases in about a second.
Worked example: s = "ab", t = "ac", k = 2, base = 2, mod = 100, budget = 1. H("ab") = (97 * 2 + 98) mod 100 = 92, H("ac") = (97 * 2 + 99) mod 100 = 93, and d("ab", "ac") = 1. The windows are not hash-equal, but the one-position allowance makes them accepted, so the return value is 1.
'''

ENTRY = "rolling_hash_equal_window_plus_budget"


def brute(s, t, k, base, mod, budget):
    if len(s) < k or len(t) < k:
        return 0
    count = 0
    for i in range(0, len(s) - k + 1):
        ws = s[i:i + k]
        for j in range(0, len(t) - k + 1):
            wt = t[j:j + k]
            hs = 0
            ht = 0
            for p in range(k):
                hs = (hs + ord(ws[p]) * pow(base, k - 1 - p, mod)) % mod
                ht = (ht + ord(wt[p]) * pow(base, k - 1 - p, mod)) % mod
            if hs == ht:
                count += 1
                continue
            d = 0
            for p in range(k):
                if ws[p] != wt[p]:
                    d += 1
            if d <= budget:
                count += 1
    return count


def gen_small(rng):
    tuples = [
        ("", "", 1, 2, 100, 0),
        ("a", "a", 2, 2, 100, 0),
        ("a", "a", 1, 2, 100, 0),
        ("ab", "ab", 2, 2, 100, 0),
        ("ab", "ac", 2, 2, 100, 1),
        ("ab", "ac", 2, 2, 100, 0),
        ("ab", "ba", 2, 2, 100, 1),
        ("abc", "abc", 3, 2, 1000003, 1),
        ("abc", "abd", 3, 2, 1000003, 1),
        ("abc", "abd", 3, 2, 1000003, 0),
        ("a", "c", 1, 2, 2, 0),
        ("a", "c", 1, 2, 2, 1),
        ("aa", "aa", 2, 2, 2, 0),
        ("ab", "ba", 2, 2, 2, 1),
        ("abc", "abc", 1, 2, 100, 0),
        ("abc", "abc", 3, 2, 1000003, 0),
        ("ab", "ab", 1, 2, 100, 0),
        ("abc", "abc", 2, 2, 1000003, 1),
    ]
    for _ in range(25):
        n = rng.randint(0, 6)
        m = rng.randint(0, 6)
        k = rng.randint(1, 4)
        budget = rng.choice([0, 1])
        base = rng.choice([2, 3, 10])
        mod = rng.choice([2, 3, 7, 100, 1000])
        alpha = "ab" if rng.random() < 0.5 else "abc"
        s = "".join(rng.choice(alpha) for _ in range(n))
        t = "".join(rng.choice(alpha) for _ in range(m))
        tuples.append((s, t, k, base, mod, budget))
    return tuples


def gen_large(rng):
    tuples = []
    alpha = "abcd"
    for _ in range(3):
        s = "".join(rng.choice(alpha) for _ in range(200000))
        t = "".join(rng.choice(alpha) for _ in range(200000))
        tuples.append((s, t, 8, 91138233, 2 ** 64, 1))
    return tuples
