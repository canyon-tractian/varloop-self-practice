SPEC = '''
rolling_lcp_xor_length_kth(s, w, m, t, k)

Given a lowercase string s of length n, a window size w, a minimum LCP m, a maximum xor_length t, and a positive integer k, consider every contiguous window W_i = s[i:i+w] for i = 0, 1, ..., n-w.

For a pair of windows i < j:
- lcp(i, j) is the length of the common prefix of W_i and W_j, between 0 and w.
- xor_value(i) is the XOR of ord(c) for every character c in W_i.
- xor_length(i, j) is the bit_length of xor_value(i) ^ xor_value(j); in particular, 0 means the two xor_values are equal.
- The pair is valid when lcp(i, j) >= m and xor_length(i, j) <= t.

Return the kth valid pair in lexicographic order of (i, j), as a tuple (i, j) of 0-based window start indices. If there are fewer than k valid pairs, return None. If n < w, return None.

Input limits: 0 <= n <= 200000, 1 <= w <= 64, 0 <= m <= w, 0 <= t <= 32, 1 <= k <= 1000000000. The solution must handle the largest sizes in about a second.

Worked example:
rolling_lcp_xor_length_kth("ababa", 2, 1, 7, 1)
Windows are "ab", "ba", "ab", "ba". All xor_values are 3, so every xor_length is 0. The pairs with lcp >= 1 are (0, 2) and (1, 3). The first is (0, 2), so the return value is (0, 2).
'''

ENTRY = "rolling_lcp_xor_length_kth"

def brute(s, w, m, t, k):
    n = len(s)
    if n < w:
        return None
    pref = [0] * (n + 1)
    for i, ch in enumerate(s):
        pref[i + 1] = pref[i] ^ ord(ch)
    vals = [pref[i + w] ^ pref[i] for i in range(n - w + 1)]

    def lcp(i, j):
        a = s[i:i + w]
        b = s[j:j + w]
        p = 0
        while p < w and a[p] == b[p]:
            p += 1
        return p

    pairs = []
    for i in range(len(vals)):
        for j in range(i + 1, len(vals)):
            if lcp(i, j) >= m and ((vals[i] ^ vals[j]).bit_length() <= t):
                pairs.append((i, j))
    if len(pairs) < k:
        return None
    return pairs[k - 1]

def gen_small(rng):
    cases = [
        ("", 1, 0, 0, 1),
        ("a", 1, 0, 0, 1),
        ("aa", 1, 1, 0, 1),
        ("ab", 2, 1, 0, 1),
        ("ab", 1, 0, 0, 1),
        ("ab", 1, 0, 2, 1),
        ("aa", 2, 2, 0, 1),
        ("aaa", 2, 2, 0, 1),
        ("aba", 2, 1, 0, 1),
        ("aba", 2, 0, 0, 1),
        ("ababa", 2, 1, 7, 1),
        ("ababa", 2, 1, 7, 2),
        ("ababa", 2, 1, 7, 3),
        ("abc", 1, 0, 7, 1),
        ("abc", 1, 0, 1, 1),
        ("abc", 1, 0, 2, 1),
        ("aaaa", 2, 1, 0, 2),
        ("aaaa", 2, 2, 0, 3),
        ("ab", 1, 1, 0, 1),
        ("aa", 1, 0, 0, 2),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 8)
        s = "".join(rng.choice("ab") for _ in range(n))
        w = rng.randint(1, 6)
        m = rng.randint(0, w)
        t = rng.randint(0, 8)
        k = rng.randint(1, 4)
        cases.append((s, w, m, t, k))
    return cases

def gen_large(rng):
    cases = []
    for n, w, m, t, k in [
        (200000, 32, 1, 7, 1),
        (200000, 64, 2, 7, 1),
        (150000, 16, 0, 0, 1),
    ]:
        s = "".join(rng.choice("abc") for _ in range(n))
        cases.append((s, w, m, t, k))
    return cases
