SPEC = '''
rolling_hash_suffix_border_window_minmax(s, lefts, lo, hi)

Given a lowercase string s of length n, a list lefts of distinct integers in [0, n), and integers 1 <= lo <= hi <= 32, for each left index i in lefts consider every right endpoint j with i + lo <= j <= min(n, i + hi). Let t = s[i:j] and m = j - i.

A substring t has a border if there exists b with 1 <= b < m such that t[:b] == t[m-b:].

The rolling hash of t is h(t) = (sum_{p=0}^{m-1} value(t[p]) * 131^(m-1-p)) mod 1000000007, where value(c) = ord(c) - ord('a') + 1.

For each i, keep only j whose t has a border. Build a histogram of the hashes h(t) over those kept j values. Let fmin be the minimum count in that histogram. Return the rightmost kept j whose hash has count fmin. If no j is kept, return -1.

Return a list of integers, one per i in lefts, in the same order as lefts.

Limits: 0 <= n <= 200000, 0 <= len(lefts) <= 3000, 1 <= lo <= hi <= 32, lefts are distinct. A solution must handle the largest sizes in about a second.

Worked example:
rolling_hash_suffix_border_window_minmax("ababa", [0, 1, 2], 2, 3) == [3, 4, 5]
'''

ENTRY = "rolling_hash_suffix_border_window_minmax"

def brute(s, lefts, lo, hi):
    MOD = 1000000007
    BASE = 131

    def value(ch):
        return ord(ch) - ord('a') + 1

    def hash_str(t):
        h = 0
        for ch in t:
            h = (h * BASE + value(ch)) % MOD
        return h

    def has_border(t):
        m = len(t)
        for b in range(1, m):
            if t[:b] == t[m - b:]:
                return True
        return False

    answers = []
    for i in lefts:
        candidates = []
        for j in range(i + lo, len(s) + 1):
            m = j - i
            t = s[i:j]
            h = hash_str(t)
            if m > hi:
                continue
            if not has_border(t):
                continue
            candidates.append((j, h))

        if not candidates:
            answers.append(-1)
            continue

        counts = {}
        for j, h in candidates:
            counts[h] = counts.get(h, 0) + 1
        fmin = min(counts.values())
        best = -1
        for j, h in candidates:
            if counts[h] == fmin:
                best = j
        answers.append(best)
    return answers

def gen_small(rng):
    cases = [
        ("", [], 1, 1),
        ("a", [0], 1, 1),
        ("a", [0], 2, 3),
        ("aa", [0], 1, 2),
        ("aa", [0], 2, 2),
        ("ab", [0], 2, 2),
        ("aba", [0], 3, 3),
        ("ababa", [0, 1, 2], 2, 3),
        ("aaaa", [0], 2, 3),
        ("abba", [0], 2, 4),
        ("aaaaaa", [0], 2, 6),
        ("abcabc", [0], 3, 6),
        ("abcba", [0], 3, 5),
        ("aaab", [0], 2, 4),
        ("abcab", [0], 2, 5),
        ("aa", [0, 0], 2, 2),
        ("abc", [0, 1], 1, 3),
        ("aaaaaaaa", [0, 1, 2], 2, 4),
        ("abab", [0], 2, 4),
        ("aaaa", [0], 1, 4),
    ]
    for _ in range(18):
        n = rng.randint(0, 7)
        s = ''.join(rng.choice('ab') for _ in range(n))
        lefts = list(rng.sample(range(n), rng.randint(0, min(3, n)))) if n else []
        lo = rng.randint(1, 3)
        hi = rng.randint(lo, 5)
        cases.append((s, lefts, lo, hi))
    return cases

def gen_large(rng):
    cases = []
    for lo, hi in [(1, 32), (3, 32), (1, 20)]:
        n = 200000
        s = ''.join(rng.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(n))
        lefts = sorted(rng.sample(range(n), 3000))
        cases.append((s, lefts, lo, hi))
    return cases
