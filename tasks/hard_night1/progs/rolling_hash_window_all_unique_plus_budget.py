SPEC = '''
rolling_hash_window_all_unique_plus_budget(s, W, B)

Return the number of length-W windows in the cyclic string formed by repeating s that are "all unique plus budget B".

Definitions:
- Let n = len(s). If n == 0, return 0.
- The cyclic string is s repeated indefinitely.
- For each start index i in [0, n), the window is the length-W cyclic substring starting at i.
- Let d(window) be the number of distinct characters in the window.
- Let excess(window) = W - d(window), i.e. the number of characters that must be discarded to make the window all-unique.
- A window qualifies iff excess(window) <= B.
- Return the count of qualifying windows.

Rules:
- s is a nonempty string when n > 0.
- 1 <= W <= n.
- 0 <= B <= W.
- The answer is a Python int.
- Input size limits: n <= 200000, W <= n, B <= W. The solution must handle the largest sizes in about a second.

Worked example:
rolling_hash_window_all_unique_plus_budget("abca", 3, 1) == 4
The windows are "abc", "bca", "cab", and "aab"; the first three have excess 0 and "aab" has excess 1, so all four qualify.
'''

ENTRY = "rolling_hash_window_all_unique_plus_budget"

def brute(s, W, B):
    n = len(s)
    if n == 0:
        return 0
    reps = (W // n) + 1
    t = s * reps
    ans = 0
    for i in range(n):
        w = t[i:i + W]
        excess = W - len(set(w))
        if excess <= B:
            ans += 1
    return ans

def gen_small(rng):
    return [
        ("", 1, 0),
        ("a", 1, 0),
        ("a", 1, 5),
        ("aa", 2, 0),
        ("aa", 2, 1),
        ("aa", 2, 2),
        ("ab", 2, 0),
        ("ab", 2, 1),
        ("abc", 3, 0),
        ("abc", 3, 1),
        ("abc", 3, 2),
        ("aab", 3, 0),
        ("aab", 3, 1),
        ("aab", 3, 2),
        ("aabb", 4, 1),
        ("aabb", 4, 2),
        ("aabb", 4, 3),
        ("abca", 3, 1),
        ("abca", 3, 0),
        ("abca", 3, 2),
        ("abcab", 5, 0),
        ("abcab", 5, 1),
        ("abcab", 5, 2),
        ("abcab", 5, 3),
        ("aaaa", 4, 0),
        ("aaaa", 4, 3),
        ("aaaa", 4, 4),
        ("abab", 4, 1),
        ("abab", 4, 2),
    ]

def gen_large(rng):
    alphabet = "abc"
    s1 = "".join(rng.choice(alphabet) for _ in range(200000))
    s2 = "".join(rng.choice(alphabet) for _ in range(200000))
    s3 = "".join(rng.choice(alphabet) for _ in range(200000))
    return [
        (s1, 200000, 2),
        (s2, 100000, 5),
        (s3, 200000, 0),
    ]
