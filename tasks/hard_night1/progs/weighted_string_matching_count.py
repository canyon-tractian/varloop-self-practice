SPEC = '''
weighted_string_matching_count(text: str, patterns: list[str]) -> int

Return the sum, over all entries in the patterns list, of the number of distinct start indices i in text such that text[i:i + len(p)] == p for that pattern p.

Rules:
- Patterns are nonempty strings.
- Overlapping occurrences are counted separately by their start index.
- If the same pattern appears multiple times in the patterns list, it is counted once for each list entry.
- If text is empty or patterns is empty, return 0.
- Input limits: 0 <= len(text) <= 200000; 0 <= len(patterns) <= 200; 1 <= len(p) <= 50 for every pattern p; all characters are lowercase ASCII letters.
- The solution must handle the largest sizes in about a second.

Worked example:
text = "aaaa"
patterns = ["aa", "a"]
Pattern "aa" occurs at start indices 0, 1, and 2: 3.
Pattern "a" occurs at start indices 0, 1, 2, and 3: 4.
Return 3 + 4 = 7.
'''

ENTRY = "weighted_string_matching_count"

def brute(text, patterns):
    total = 0
    for p in patterns:
        L = len(p)
        count = 0
        for i in range(0, len(text) - L + 1):
            if text[i:i + L] == p:
                count += 1
        total += count
    return total

def gen_small(rng):
    cases = [
        ("", []),
        ("", ["a"]),
        ("a", []),
        ("a", ["a"]),
        ("a", ["b"]),
        ("aa", ["a", "aa"]),
        ("aaaa", ["aa", "a"]),
        ("abab", ["ab", "ba", "abab"]),
        ("aaaa", ["aa", "aa"]),
        ("abc", ["abc", "ab", "bc", "abcd"]),
        ("aaaa", ["aaa", "aa", "a"]),
        ("mississippi", ["iss", "ss", "mis", "ippi"]),
        ("abcabc", ["abc", "ab", "bc", "cab"]),
        ("aaaaaa", ["aa", "aaa", "aaaa"]),
        ("abcba", ["abc", "cba", "abcba"]),
        ("aa", ["aa", "a", "aa"]),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 8)
        text = ''.join(rng.choice('ab') for _ in range(n))
        m = rng.randint(0, 3)
        patterns = []
        for _ in range(m):
            L = rng.randint(1, 3)
            patterns.append(''.join(rng.choice('ab') for _ in range(L)))
        cases.append((text, patterns))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        text = ''.join(rng.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(200000))
        patterns = []
        for _ in range(200):
            start = rng.randint(0, len(text) - 50)
            patterns.append(text[start:start + 50])
        cases.append((text, patterns))
    return cases
