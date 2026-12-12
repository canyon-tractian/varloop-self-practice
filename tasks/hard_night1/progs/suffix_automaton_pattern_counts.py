SPEC = '''suffix_automaton_pattern_counts(text: str, patterns: list[str]) -> list[int]

Given a text and a list of nonempty patterns, return a list of integers with one entry for each pattern, in the same order. The entry for a pattern is the number of starting positions i in text such that text[i:i + len(pattern)] == pattern. Overlapping occurrences are counted separately. Repeated patterns are counted once for each occurrence of that pattern in the patterns list.

Rules:
- text and every pattern consist only of lowercase ASCII letters.
- text may be empty; every pattern is nonempty.
- patterns may contain duplicates.
- The returned list has exactly len(patterns) entries.
- Input limits: len(text) <= 400000; len(patterns) <= 500; each pattern length <= 60; total pattern length <= 30000. A solution must handle the largest inputs in about one second.

Worked example:
text = "abcabc"
patterns = ["abc", "ab", "bc", "ca"]
return [2, 2, 2, 0]
'''

ENTRY = "suffix_automaton_pattern_counts"

def brute(text, patterns):
    counts = []
    for pattern in patterns:
        count = 0
        plen = len(pattern)
        for i in range(0, len(text) - plen + 1):
            if text.startswith(pattern, i):
                count += 1
        counts.append(count)
    return counts

def gen_small(rng):
    alphabet = "ab"
    cases = [
        ("", ["a"]),
        ("a", ["a"]),
        ("aa", ["a", "aa", "aaa"]),
        ("ab", ["b", "a", "ab", "ba"]),
        ("aaaa", ["a", "aa", "aaa", "aaaa", "aaaaa"]),
        ("abcabc", ["abc", "ab", "bc", "ca", "abc"]),
        ("hello", ["ell", "lo", "hello", "world"]),
        ("aaaaaa", ["a", "aa", "aaa", "aaaa", "aaaaa", "aaaaaa"]),
        ("abc", ["abc", "ab", "bc", "c", "a"]),
        ("mississippi", ["iss", "ss", "miss", "ippi", "mississippi"]),
    ]
    while len(cases) < 30:
        text = "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 7)))
        patterns = []
        for _ in range(rng.randint(1, 5)):
            length = rng.randint(1, 4)
            patterns.append("".join(rng.choice(alphabet) for _ in range(length)))
        cases.append((text, patterns))
    return cases

def gen_large(rng):
    alphabet = "abcd"
    cases = []
    for _ in range(3):
        text = "".join(rng.choice(alphabet) for _ in range(400000))
        patterns = [
            "".join(rng.choice(alphabet) for _ in range(60))
            for _ in range(500)
        ]
        cases.append((text, patterns))
    return cases
