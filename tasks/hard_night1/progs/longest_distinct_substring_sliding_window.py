SPEC = '''
Given a string s and an integer k, return the length of the longest substring of s that contains at most k distinct characters.

Function signature:
    longest_distinct_substring_sliding_window(s: str, k: int) -> int

Rules:
- s may be empty.
- k is an integer with 0 <= k <= 10**9.
- A substring is a contiguous nonempty sequence of characters of s.
- The number of distinct characters in a substring is the size of the set of characters it contains.
- Return the maximum length over all substrings whose distinct-character count is at most k.
- If s is empty, return 0.
- If k == 0 and s is nonempty, no nonempty substring qualifies, so return 0.
- If k is large enough to cover every distinct character in s, return len(s).
- Input size limits: 0 <= len(s) <= 200000; k is an integer from 0 to 10**9.
- The solution must handle the largest inputs in about a second.

Worked example:
    longest_distinct_substring_sliding_window("aabbcc", 2) == 4
    The substring "aabb" contains two distinct characters and has length 4.
'''

ENTRY = "longest_distinct_substring_sliding_window"

def brute(s, k):
    best = 0
    n = len(s)
    for i in range(n):
        counts = {}
        for j in range(i, n):
            ch = s[j]
            counts[ch] = counts.get(ch, 0) + 1
            if len(counts) > k:
                break
            best = max(best, j - i + 1)
    return best

def gen_small(rng):
    cases = [
        ("", 0), ("", 1), ("", 100),
        ("a", 0), ("a", 1), ("a", 5),
        ("aa", 0), ("aa", 1), ("aa", 2),
        ("ab", 0), ("ab", 1), ("ab", 2), ("ab", 3),
        ("abc", 0), ("abc", 1), ("abc", 2), ("abc", 3), ("abc", 4),
        ("aabb", 1), ("aabb", 2), ("aabb", 3),
        ("abba", 1), ("abba", 2), ("abba", 3),
        ("abcab", 2), ("abcab", 3),
        ("aaaa", 1), ("aaaa", 2),
        ("aaabbb", 1), ("aaabbb", 2),
        ("hello", 2), ("hello", 3), ("hello", 4), ("hello", 5), ("hello", 10),
    ]
    alphabet = "abc"
    for _ in range(12):
        length = rng.randint(0, 7)
        s = "".join(rng.choice(alphabet) for _ in range(length))
        k = rng.randint(0, 3)
        cases.append((s, k))
    return cases

def gen_large(rng):
    alphabet = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    s1 = "".join(rng.choice(alphabet) for _ in range(200000))
    s2 = "".join(rng.choice(alphabet) for _ in range(200000))
    s3 = "".join(rng.choice(alphabet) for _ in range(200000))
    return [(s1, 1), (s2, 20), (s3, 62)]
