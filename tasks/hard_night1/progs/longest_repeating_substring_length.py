SPEC = '''
Task: given a string s, return the length of the longest substring of s that occurs at least twice.

Signature:
longest_repeating_substring_length(s: str) -> int

Rules:
- A substring is a contiguous nonempty sequence of characters.
- Occurrences may overlap.
- If no nonempty substring occurs at least twice, return 0.
- s consists only of lowercase ASCII letters ('a'-'z').
- Input size limit: len(s) <= 100000.
- The solution must handle the largest sizes in about a second.

Worked example:
longest_repeating_substring_length("abcabc") == 3
because "abc" occurs twice and no longer substring occurs twice.
'''

ENTRY = "longest_repeating_substring_length"

def brute(s):
    n = len(s)
    if n < 2:
        return 0
    for length in range(n, 0, -1):
        seen = set()
        for i in range(0, n - length + 1):
            sub = s[i:i + length]
            if sub in seen:
                return length
            seen.add(sub)
    return 0

def gen_small(rng):
    strings = [
        "",
        "a",
        "aa",
        "ab",
        "abc",
        "aaaa",
        "abab",
        "abcabc",
        "abcabcabc",
        "aaab",
        "abca",
        "abba",
        "abcab",
        "abcabd",
        "aaabaa",
        "abcabcd",
        "abcabcabd",
        "aaaaaa",
        "ababab",
        "abcabcabcab",
        "aaaaaaaa",
        "abababab",
        "abcabcabcabc",
        "abcabcabcabd",
        "abcabcabcabcd",
        "abcabcabcabcde",
        "aaaaaaaaaa",
        "abcabcabcabcab",
        "abcabcabcabcabc",
        "abcabcabcabcabcd",
    ]
    return [(s,) for s in strings]

def gen_large(rng):
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    n = 100000

    block = ''.join(rng.choice(alphabet) for _ in range(1000))
    s1 = block * 100

    chars = [rng.choice(alphabet) for _ in range(n)]
    rep_len = 5000
    rep = ''.join(rng.choice(alphabet) for _ in range(rep_len))
    for start in (1000, 50000):
        for i in range(rep_len):
            chars[start + i] = rep[i]
    s2 = ''.join(chars)

    s3 = 'a' * n

    return [(s1,), (s2,), (s3,)]
