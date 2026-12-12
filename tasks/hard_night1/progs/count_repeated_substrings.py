SPEC = '''
count_repeated_substrings(s: str, minimum_length: int) -> int

Given a string s consisting of lowercase English letters and an integer minimum_length, return the number of distinct substrings t of s such that len(t) >= minimum_length and t occurs at least twice in s. Occurrences may overlap. If minimum_length > len(s), return 0.

Input limits: 0 <= len(s) <= 5000; 1 <= minimum_length <= len(s) + 1. The solution must handle the largest inputs in about one second.

Worked example: count_repeated_substrings("abcabc", 2) == 4.
'''

ENTRY = "count_repeated_substrings"

def brute(s, minimum_length):
    n = len(s)
    counts = {}
    for start in range(n):
        for end in range(start + minimum_length, n + 1):
            sub = s[start:end]
            counts[sub] = counts.get(sub, 0) + 1
    return sum(1 for count in counts.values() if count >= 2)

def gen_small(rng):
    fixed = [
        ("", 1),
        ("a", 1),
        ("a", 2),
        ("aa", 1),
        ("aa", 2),
        ("aa", 3),
        ("ab", 1),
        ("ab", 2),
        ("abc", 1),
        ("abc", 2),
        ("abc", 3),
        ("abc", 4),
        ("abcabc", 2),
        ("abcabc", 3),
        ("abcabc", 4),
        ("abcabc", 7),
        ("aaaa", 2),
        ("aaaa", 3),
        ("aaaa", 4),
        ("aaaa", 5),
        ("abab", 2),
        ("abab", 3),
        ("abab", 4),
        ("abab", 5),
        ("aab", 2),
        ("aab", 3),
        ("aab", 4),
        ("aaab", 2),
        ("aaab", 3),
        ("aaab", 4),
        ("aaab", 5),
        ("abcab", 2),
        ("abcab", 3),
        ("abcab", 4),
        ("abcab", 5),
        ("abcab", 6),
    ]
    random_tuples = []
    for _ in range(12):
        n = rng.randint(0, 5)
        s = "".join(rng.choice("ab") for _ in range(n))
        m = rng.randint(1, n + 1)
        random_tuples.append((s, m))
    return fixed + random_tuples

def gen_large(rng):
    structured = "ab" * 2500
    random_s = "".join(rng.choice("ab") for _ in range(5000))
    return [
        (structured, 1),
        (random_s, 1000),
        (structured, 2500),
    ]
