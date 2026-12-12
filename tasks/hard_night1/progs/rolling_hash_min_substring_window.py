SPEC = r'''
rolling_hash_min_substring_window(text: str, patterns: list[str]) -> tuple[int, int] | None

Find the shortest contiguous substring (window) of `text` that contains every string in `patterns` as a substring at least once.

Rules:
- `text` is a string of length 0..150000.
- `patterns` is a list of 0..50 nonempty strings; each pattern has length 1..32, and the sum of pattern lengths is at most 1500.
- Duplicate patterns in `patterns` are required only once.
- A window is half-open [start, end), with 0 <= start <= end <= len(text).
- If `patterns` is empty, return (0, 0).
- Otherwise return the half-open interval of minimum length whose substring contains all required patterns. If several windows have the same minimum length, return the one with the smallest start index.
- If no such window exists, return None.
- The solution must handle the largest inputs in about one second.

Worked example:
rolling_hash_min_substring_window("abcabc", ["abc", "cab"]) == (2, 6)
'''

ENTRY = "rolling_hash_min_substring_window"

def brute(text, patterns):
    if not patterns:
        return (0, 0)
    n = len(text)
    need = set(patterns)
    best_len = None
    best = None
    for start in range(n + 1):
        for end in range(start + 1, n + 1):
            window = text[start:end]
            if all(p in window for p in need):
                length = end - start
                if best_len is None or length < best_len:
                    best_len = length
                    best = (start, end)
    return best

def gen_small(rng):
    cases = [
        ("", []),
        ("", ["a"]),
        ("abc", []),
        ("abc", ["a"]),
        ("abc", ["a", "c"]),
        ("abc", ["c", "a"]),
        ("abc", ["b", "a", "c"]),
        ("abc", ["a", "b", "c", "d"]),
        ("aaaa", ["aa"]),
        ("aaaa", ["aa", "aa"]),
        ("abab", ["ab", "ba"]),
        ("abab", ["ab", "ab"]),
        ("abcab", ["abc", "bc"]),
        ("abcab", ["bca", "abc"]),
        ("hello world", ["hello", "world"]),
        ("hello world", ["world", "hello"]),
        ("hello world", ["hello", "mars"]),
        ("abcabc", ["abc", "cab"]),
        ("abcabc", ["abc", "abc", "abc"]),
        ("abc", ["ab", "bc"]),
        ("abc", ["ac"]),
        ("abc", ["a", "b", "c", "a"]),
        ("abc", ["ab", "bc", "abc"]),
        ("abc", ["abc", "ab", "bc"]),
        ("abc", ["a", "c", "b"]),
    ]
    alphabet = "abc"
    for _ in range(30):
        n = rng.randint(0, 6)
        text = "".join(rng.choice(alphabet) for _ in range(n))
        k = rng.randint(0, 3)
        patterns = []
        for _ in range(k):
            plen = rng.randint(1, 2)
            patterns.append("".join(rng.choice(alphabet) for _ in range(plen)))
        cases.append((text, patterns))
    return cases

def gen_large(rng):
    cases = []
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    for _ in range(3):
        patterns = []
        seen = set()
        while len(patterns) < 25:
            p = "".join(rng.choice(alphabet) for _ in range(8))
            if p not in seen:
                seen.add(p)
                patterns.append(p)
        patterns.append(patterns[0])
        segments = []
        for p in patterns[:25]:
            segments.append(p)
            segments.append("".join(rng.choice(alphabet) for _ in range(rng.randint(80, 140))))
        text = "".join(segments)
        while len(text) < 150000:
            text += "".join(rng.choice(alphabet) for _ in range(997))
        if len(text) > 150000:
            text = text[:150000]
        cases.append((text, patterns))
    return cases
