SPEC = '''
cyclic_string_border_period_count(s, border_lengths, t)

Given a cyclic string s of length n and a list border_lengths of distinct positive integers b_i (1 <= b_i <= n), count the number of rotations r in [0, n) such that for at least t of the requested border lengths b_i, the prefix of length b_i of the rotated string rot_r = s[r:] + s[:r] equals the reverse of the suffix of length b_i of rot_r.

Equivalently, with indices modulo n, for i = 0, ..., b_i - 1,
    s[(r + i) mod n] == s[(r - 1 - i) mod n].

Return the integer count of such rotations.

Rules:
- s may be empty; n = 0 returns 0.
- border_lengths may be empty. If t = 0, every rotation counts; otherwise the answer is 0.
- t is an integer with 0 <= t <= len(border_lengths).
- Indices are cyclic.
- Sizes: 0 <= n <= 200000; 0 <= len(border_lengths) <= 5000; 1 <= b_i <= n; 0 <= t <= len(border_lengths).
- The solution must handle the largest inputs in about one second.

Worked example:
s = "abba", border_lengths = [1, 2], t = 1.
- r = 0: rot_r = "abba"; b = 1 and b = 2 are both good, so this rotation counts.
- r = 1: rot_r = "bbaa"; neither b = 1 nor b = 2 is good.
- r = 2: rot_r = "baab"; b = 1 and b = 2 are both good, so this rotation counts.
- r = 3: rot_r = "aabb"; neither b = 1 nor b = 2 is good.
Return 2.
'''

ENTRY = "cyclic_string_border_period_count"

def brute(s, border_lengths, t):
    n = len(s)
    answer = 0
    for r in range(n):
        rot = s[r:] + s[:r]
        good = 0
        for b in border_lengths:
            if rot[:b] == rot[-b:][::-1]:
                good += 1
        if good >= t:
            answer += 1
    return answer

def gen_small(rng):
    cases = [
        ("", [], 0),
        ("a", [], 0),
        ("a", [1], 1),
        ("a", [1], 0),
        ("aa", [1, 2], 1),
        ("ab", [1], 1),
        ("ab", [1], 0),
        ("aaaa", [1, 2, 3, 4], 4),
        ("abba", [1, 2], 1),
        ("abba", [1, 2], 2),
        ("abba", [1, 2], 0),
        ("abc", [1, 2, 3], 2),
        ("aaaa", [2], 1),
        ("abba", [3], 1),
        ("aa", [2], 1),
        ("ba", [1], 1),
        ("abba", [1], 1),
        ("abba", [2], 1),
        ("aaaa", [4], 1),
        ("abba", [4], 1),
        ("abcba", [2], 1),
        ("abcba", [5], 1),
        ("aab", [1, 2], 1),
        ("aab", [1, 2], 2),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 7)
        s = "".join(rng.choice("ab") for _ in range(n))
        m = rng.randint(0, min(3, n))
        bs = sorted(rng.sample(range(1, n + 1), m)) if n else []
        t = rng.randint(0, len(bs))
        cases.append((s, bs, t))
    return cases

def gen_large(rng):
    n = 200000
    bs = list(range(1, 5001))
    s1 = "a" * 100000 + "b" * 100000
    s2 = "a" * 150000 + "b" * 50000
    s3 = "a" * n
    return [
        (s1, bs, 2500),
        (s2, bs, 4000),
        (s3, bs, 5000),
    ]
