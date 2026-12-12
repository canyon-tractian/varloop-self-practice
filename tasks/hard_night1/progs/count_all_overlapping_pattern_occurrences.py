SPEC = '''You are given a text string and a list of nonempty patterns. Define count_all_overlapping_pattern_occurrences(text, patterns). For each pattern p in patterns, count every start index i such that text[i:i + len(p)] == p. Overlapping occurrences are allowed and are counted separately, including an occurrence of p overlapping another occurrence of p and occurrences of different patterns overlapping. If the same pattern appears multiple times in the patterns list, each list entry is counted separately. Return the sum of these counts over all pattern list entries. If text is empty or patterns is empty, return 0. Constraints: 0 <= len(text) <= 200000; 0 <= len(patterns) <= 100; every pattern has length between 1 and 100; the sum of the pattern lengths is at most 5100. The solution must handle the largest inputs in about one second. Worked example: count_all_overlapping_pattern_occurrences("ababa", ["ab", "ba"]) returns 4, because "ab" occurs at starts 0 and 2 and "ba" occurs at starts 1 and 3.'''

ENTRY = "count_all_overlapping_pattern_occurrences"

def brute(text, patterns):
    total = 0
    for pat in patterns:
        plen = len(pat)
        for i in range(0, len(text) - plen + 1):
            if text.startswith(pat, i):
                total += 1
    return total

def gen_small(rng):
    cases = [
        ("", ["a"]),
        ("abc", []),
        ("abc", ["abc"]),
        ("abc", ["abcd"]),
        ("aaaa", ["aa"]),
        ("aaaa", ["aaa"]),
        ("ababa", ["ab", "ba"]),
        ("abc", ["a", "b", "c"]),
        ("abc", ["a", "a"]),
        ("aaaa", ["aa", "aa"]),
        ("hello", ["ell", "ll"]),
        ("aaaa", ["a"]),
        ("ab", ["ab", "ba", "aa", "bb"]),
        ("aaaa", ["aaaa"]),
        ("aaaa", ["aaaa", "aa"]),
        ("abc", ["c", "b", "a"]),
        ("abc", ["bc", "cb"]),
        ("aa", ["a", "aa"]),
        ("aaaa", ["aa", "aaa", "aaaa"]),
        ("abab", ["ab", "ba", "aba", "bab"]),
        ("abc", ["abc", "abc", "abc"]),
        ("abc", ["ab", "bc", "ca"]),
        ("aaaa", ["aa", "aaaa"]),
        ("abab", ["ab", "ba"]),
    ]
    for _ in range(8):
        n = rng.randint(0, 6)
        text = "".join(rng.choices("ab", k=n))
        m = rng.randint(0, 3)
        patterns = []
        for _ in range(m):
            plen = rng.randint(1, 3)
            patterns.append("".join(rng.choices("ab", k=plen)))
        cases.append((text, patterns))
    return cases

def gen_large(rng):
    n = 200000

    text1 = "a" * n
    patterns1 = ["a" * k for k in range(1, 101)]

    text2 = "".join(rng.choices("abcd", k=n))
    patterns2 = []
    seen = set()
    while len(patterns2) < 100:
        p = "".join(rng.choices("abcd", k=20))
        if p not in seen:
            seen.add(p)
            patterns2.append(p)

    text3 = "ab" * (n // 2)
    patterns3 = []
    for length in range(1, 51):
        patterns3.append(("ab" * ((length + 1) // 2))[:length])
        patterns3.append(("ba" * ((length + 1) // 2))[:length])

    return [(text1, patterns1), (text2, patterns2), (text3, patterns3)]
