SPEC = '''
Task: suffix_link_count_minmax_suffix_hashes(s, w)

You are given a string s of length n over lowercase English letters and an integer array w of length n. Consider the suffix tree of s. The node for suffix i (0-based) represents s[i:]; its suffix link is the node for suffix i+1 (for i = n-1 the suffix link is the empty-suffix node). Canonical link updates assign each node a minimum-cost hash H(i) as follows: H(n) = 0, and for i < n, let L(i) be the length of the common prefix of s[i:] and s[i+1:] (with s[n:] empty, so L(n-1) = 0). Then H(i) = min(w[i], H(i+1) + L(i)).

Return the number of suffixes i in [0, n) whose value H(i) occurs exactly once among H(0), H(1), ..., H(n-1).

Input limits: 0 <= n <= 20000; s consists of lowercase letters; 0 <= w[i] <= 10^9. The solution must handle the largest inputs in about one second.

Worked example: s = "aa", w = [10, 1]. H(2) = 0; L(1) = 0 so H(1) = min(1, H(2) + 0) = 0; L(0) = 1 so H(0) = min(10, H(1) + 1) = 1. The values are [1, 0], both occur once, so the function returns 2.
'''

ENTRY = "suffix_link_count_minmax_suffix_hashes"

def brute(s, w):
    n = len(s)
    H = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        L = 0
        while i + L < n and i + 1 + L < n:
            if s[i + L] == s[i + 1 + L]:
                L += 1
            else:
                break
        H[i] = min(w[i], H[i + 1] + L)
    freq = {}
    for i in range(n):
        freq[H[i]] = freq.get(H[i], 0) + 1
    return sum(1 for i in range(n) if freq[H[i]] == 1)

def gen_small(rng):
    cases = [
        ("", []),
        ("a", [0]),
        ("a", [5]),
        ("aa", [1, 1]),
        ("aa", [2, 1]),
        ("ab", [3, 4]),
        ("ba", [1, 2]),
        ("abc", [1, 2, 3]),
        ("aaa", [9, 1, 1]),
        ("abba", [5, 1, 1, 5]),
        ("aaaa", [4, 3, 2, 1]),
        ("aaaa", [1, 2, 3, 4]),
        ("ab", [0, 0]),
        ("aa", [0, 0]),
        ("abc", [7, 7, 7]),
        ("aaaaaa", [10, 9, 8, 7, 6, 5]),
        ("aaaaaa", [5, 6, 7, 8, 9, 10]),
        ("abcabc", [1, 2, 3, 1, 2, 3]),
        ("aaaaaaaa", [8, 7, 6, 5, 4, 3, 2, 1]),
        ("aaaaaaaa", [1, 2, 3, 4, 5, 6, 7, 8]),
        ("abcba", [1, 2, 3, 2, 1]),
        ("aaab", [1, 2, 3, 4]),
        ("baaa", [4, 3, 2, 1]),
        ("aaabaa", [1, 2, 3, 4, 5, 6]),
        ("aaaaaaaaaa", list(range(10))),
        ("aaaaaaaaaa", list(reversed(range(10)))),
        ("abcabcabc", [1, 2, 3, 4, 5, 6, 7, 8, 9]),
        ("aaaaaaaaaaaa", [1] * 12),
        ("aaaaaaaaaaaaaaaa", [0] * 16),
        ("aaaaaaaaaaaaaaaaaaaa", [0] * 20),
    ]
    for _ in range(12):
        n = rng.randint(0, 8)
        s = "".join(rng.choice("ab") for _ in range(n))
        w = [rng.randint(0, 5) for _ in range(n)]
        cases.append((s, w))
    return cases

def gen_large(rng):
    n = 20000
    cases = []
    s1 = "a" * n
    w1 = list(range(n))
    cases.append((s1, w1))
    s2 = "".join(rng.choice("ab") for _ in range(n))
    w2 = [rng.randint(0, 10 ** 9) for _ in range(n)]
    cases.append((s2, w2))
    s3 = "ab" * (n // 2) + ("a" if n % 2 else "")
    w3 = [(i * 37 + 11) % 1000 for i in range(n)]
    cases.append((s3, w3))
    return cases
