SPEC = '''
Define aho_corasick_stream_substring_counts(stream: str, patterns: list[str]) -> list[list[int]].

The stream is a string of lowercase ASCII letters. patterns is a list of nonempty lowercase-letter strings. The same pattern may appear multiple times in patterns; each occurrence in patterns gets its own output row.

For 1 <= p <= len(stream), position p is the p-th stream character, counted from 1. A pattern occurrence ends at p when the last len(pattern) characters ending at p equal that pattern.

Return a list out with len(out) == len(patterns). For each pattern i, out[i] is a list of length len(stream) + 1. out[i][0] == 0. For 1 <= p <= len(stream), out[i][p] is the number of occurrences of patterns[i] ending at position p. Positions after len(stream) are not returned.

Rules:
- The stream may be empty.
- patterns may be empty.
- A pattern longer than the stream produces all zeros.
- Overlapping occurrences count separately.
- Duplicate patterns produce identical output rows.
- No other output is produced.

Limits:
- len(stream) <= 200000.
- len(patterns) <= 400.
- Every pattern length is between 1 and 1000.
- The sum of all pattern lengths is at most 180000.
- All characters are lowercase ASCII letters.
- A correct solution must handle the largest allowed cases in about one second.

Worked example:
aho_corasick_stream_substring_counts("aaaa", ["aa", "a", "aa"]) returns
[[0, 0, 1, 1, 1], [0, 1, 1, 1, 1], [0, 0, 1, 1, 1]]
'''

ENTRY = "aho_corasick_stream_substring_counts"

def brute(stream, patterns):
    n = len(stream)
    out = [[0] * (n + 1) for _ in patterns]
    for i, pat in enumerate(patterns):
        L = len(pat)
        for p in range(L, n + 1):
            if stream[p - L:p] == pat:
                out[i][p] += 1
    return out

def gen_small(rng):
    return [
        ("", []),
        ("", ["a"]),
        ("a", []),
        ("a", ["a"]),
        ("a", ["b"]),
        ("aa", ["a"]),
        ("aa", ["aa"]),
        ("aa", ["a", "aa"]),
        ("ab", ["a", "b", "ab", "ba"]),
        ("abab", ["ab", "ba"]),
        ("aaaa", ["aa"]),
        ("abc", ["ab", "bc", "abc", "a", "b", "c"]),
        ("mississippi", ["iss", "ssippi", "issi", "miss"]),
        ("aaaa", ["aaa", "aa"]),
        ("abcabc", ["abc", "bc", "ab"]),
        ("aaaa", ["aa", "aa"]),
        ("aaaa", ["aa", "aa", "a"]),
        ("ab", ["abc"]),
        ("ab", ["ab", "ab"]),
        ("ab", ["ab", "ab", "ab"]),
        ("aaaa", ["aaaa", "aaa", "aa", "a"]),
        ("aaaa", ["aa", "aa", "aa"]),
        ("aaaa", ["aa", "aaa", "aaaa"]),
        ("abcabc", ["abc", "abc", "bc"]),
        ("abcabc", ["abc", "abc", "abc"]),
        ("aaaa", ["a", "aa", "aaa", "aaaa"]),
        ("abab", ["ab", "ba", "ab"]),
        ("aaaa", ["aa", "aa", "aa", "a"]),
        ("aaaa", ["aaaa", "aaaa"]),
        ("aaaa", ["a", "a", "aa"]),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        stream = ''.join(rng.choices('abcd', k=n))
        patterns = []
        for _ in range(400):
            L = rng.randint(300, 450)
            patterns.append(''.join(rng.choices('abcd', k=L)))
        cases.append((stream, patterns))
    return cases
