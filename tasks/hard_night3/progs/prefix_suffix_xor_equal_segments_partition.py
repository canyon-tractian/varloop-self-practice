SPEC = '''
prefix_suffix_xor_equal_segments_partition(s: str, max_segments: int) -> int

Map each lowercase letter c to v(c) = ord(c) - ord('a'). The xor of an empty sequence is 0.

For a nonempty segment t of length L, let p = ceil(L / 2) and q = floor(L / 2).
- prefix_xor(t) is the xor of v(c) for the first p characters of t.
- suffix_xor(t) is the xor of v(c) for the remaining q characters of t.
- t is valid iff prefix_xor(t) == suffix_xor(t).

Partition s into one or more nonempty valid segments. Return the minimum possible number of segments. If max_segments is negative, return -1. If s is empty, return 0. If no valid partition exists, or the minimum number of segments exceeds max_segments, return -1.

Input limits: 0 <= len(s) <= 2500, -1 <= max_segments <= 8. The solution must handle the largest inputs in about one second.

Worked example: s = "aa", max_segments = 2. The whole string is valid because prefix_xor("aa") = 0 and suffix_xor("aa") = 0, so the answer is 1.
'''

ENTRY = "prefix_suffix_xor_equal_segments_partition"

def brute(s, max_segments):
    if max_segments < 0:
        return -1
    if s == "":
        return 0

    n = len(s)

    def xor_range(i, j):
        x = 0
        for k in range(i, j):
            x ^= ord(s[k]) - ord('a')
        return x

    def valid(i, j):
        length = j - i
        p = (length + 1) // 2
        return xor_range(i, i + p) == xor_range(i + p, j)

    best = None

    def rec(i, count):
        nonlocal best
        if count > max_segments:
            return
        if i == n:
            best = count
            return
        for j in range(i + 1, n + 1):
            if best is not None and count + 1 >= best:
                return
            if valid(i, j):
                rec(j, count + 1)

    rec(0, 0)
    return -1 if best is None else best

def gen_small(rng):
    return [
        ("", 0),
        ("", 4),
        ("a", 1),
        ("a", 0),
        ("b", 1),
        ("aa", 1),
        ("aa", 2),
        ("ab", 2),
        ("ba", 2),
        ("abc", 3),
        ("aaaa", 1),
        ("aaaa", 2),
        ("abba", 1),
        ("aabb", 2),
        ("abca", 2),
        ("aaaaaa", 2),
        ("abcabc", 3),
        ("aaaaaaaa", 2),
        ("b" * 5, 1),
        ("ab" * 4, 4),
        ("aa" * 4, 4),
        ("abc" * 2, 2),
        ("aaaaaaaaaa", 5),
        ("ab" * 5, 5),
        ("aa" * 5, 5),
    ]

def gen_large(rng):
    random_s = "".join(rng.choice("abc") for _ in range(2500))
    structured_s = "ab" * 1250
    return [
        ("a" * 2500, 5),
        (random_s, 6),
        (structured_s, 7),
    ]
