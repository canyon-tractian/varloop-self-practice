import random

SPEC = '''suffix_automaton_budget_shortest_mask(s, t, k):
Given binary strings s and t (characters '0' and '1') and an integer k >= 0, find the lexicographically smallest substring p of s (p may be empty) such that the edit distance between p and t is at most k.
Return p as a string. Return '' if no substring of s is within edit distance k of t.
Selection order: first minimize |p|, then choose the lexicographically smallest p. Lexicographic order uses '0' < '1', and a shorter string that is a prefix of another is smaller.
Input limits: |s| <= 20000, |t| <= 12, 0 <= k <= 3. The solution must handle the largest inputs in about a second.
Worked example: suffix_automaton_budget_shortest_mask('0011', '01', 1) returns '01', because '01' is a substring of s with edit distance 0 from t.
'''

ENTRY = "suffix_automaton_budget_shortest_mask"

def brute(s, t, k):
    def edit_distance(a, b):
        n, m = len(a), len(b)
        dp = [[0] * (m + 1) for _ in range(n + 1)]
        for i in range(n + 1):
            dp[i][0] = i
        for j in range(m + 1):
            dp[0][j] = j
        for i in range(1, n + 1):
            for j in range(1, m + 1):
                cost = 0 if a[i - 1] == b[j - 1] else 1
                dp[i][j] = min(
                    dp[i - 1][j] + 1,
                    dp[i][j - 1] + 1,
                    dp[i - 1][j - 1] + cost,
                )
        return dp[n][m]

    best = None
    for i in range(len(s) + 1):
        for j in range(i, len(s) + 1):
            p = s[i:j]
            if edit_distance(p, t) <= k:
                candidate = (len(p), p)
                if best is None or candidate < best:
                    best = candidate
    return best[1] if best is not None else ''

def gen_small(rng):
    cases = [
        ('', '', 0),
        ('', '0', 1),
        ('0', '', 1),
        ('0', '0', 0),
        ('1', '0', 1),
        ('1', '0', 0),
        ('01', '10', 2),
        ('00', '0', 1),
        ('00', '0', 0),
        ('01', '0', 1),
        ('10', '0', 1),
        ('11', '00', 2),
        ('010', '01', 1),
        ('010', '10', 1),
        ('0011', '01', 1),
        ('0011', '11', 1),
        ('000', '1', 1),
        ('111', '0', 1),
        ('0101', '01', 0),
        ('0101', '10', 2),
        ('001', '00', 0),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        m = rng.randint(0, 5)
        k = rng.randint(0, 2)
        s = ''.join(rng.choice('01') for _ in range(n))
        t = ''.join(rng.choice('01') for _ in range(m))
        cases.append((s, t, k))
    return cases[:30]

def gen_large(rng):
    cases = []
    for k in (2, 3, 2):
        n = 20000
        m = 12
        s = ''.join(rng.choice('01') for _ in range(n))
        t = ''.join(rng.choice('01') for _ in range(m))
        cases.append((s, t, k))
    return cases
