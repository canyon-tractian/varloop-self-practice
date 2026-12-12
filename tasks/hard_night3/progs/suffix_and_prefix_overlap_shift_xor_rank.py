import random
import string

SPEC = '''
suffix_and_prefix_overlap_shift_xor_rank(s, t, target)

Given two strings s and t over lowercase ASCII letters and an integer target in [0, 8],
consider every integer length-shift k that makes the strings overlap. For shift k, define
L = max(0, k), R = min(len(s), k + len(t)). If R <= L the alignment is invalid. Otherwise the
overlap is s[L:R], aligned with t[L-k:R-k].

Define:
- prefix_xor = XOR of the byte values of s[:L]
- suffix_xor = XOR of the byte values of t[R-k:]
- rank(k) = popcount(prefix_xor XOR suffix_xor), i.e. the number of set bits in the 8-bit XOR

Find every valid k whose rank(k) equals target. A witness for k is the tuple (k, s[L:R]).
Return the lexicographically smallest witness among all matching k, comparing k first and then
the overlap string. If no k matches, return None.

Input limits: len(s), len(t) <= 200000; target in [0, 8]. The solution must handle the
largest inputs in about one second.

Worked example:
suffix_and_prefix_overlap_shift_xor_rank("abc", "bc", 0) == (-1, "a")
'''

ENTRY = "suffix_and_prefix_overlap_shift_xor_rank"


def _xor_bytes(text):
    value = 0
    for ch in text:
        value ^= ord(ch)
    return value


def _popcount(value):
    return bin(value).count("1")


def brute(s, t, target):
    best = None
    for k in range(-len(t) + 1, len(s)):
        left = max(0, k)
        right = min(len(s), k + len(t))
        if right <= left:
            continue
        prefix_xor = _xor_bytes(s[:left])
        suffix_xor = _xor_bytes(t[right - k:])
        rank = _popcount(prefix_xor ^ suffix_xor)
        if rank == target:
            witness = (k, s[left:right])
            if best is None or witness < best:
                best = witness
    return best


def gen_small(rng):
    cases = [
        ("", "", 0),
        ("", "a", 0),
        ("a", "", 0),
        ("a", "a", 0),
        ("a", "a", 1),
        ("ab", "ba", 0),
        ("abc", "bc", 0),
        ("abc", "bc", 2),
        ("abc", "bc", 3),
        ("abc", "bc", 4),
        ("aaaa", "aa", 0),
        ("aaaa", "aa", 8),
        ("abc", "abc", 0),
        ("abc", "abc", 2),
        ("xyz", "y", 0),
        ("xyz", "z", 0),
        ("hello", "world", 0),
        ("hello", "hello", 0),
        ("hello", "hello", 8),
        ("a" * 50, "a" * 50, 0),
        ("ab" * 25, "ba" * 25, 0),
        ("abc" * 10, "abc" * 10, 0),
        ("abc" * 10, "abc" * 10, 8),
        ("abcdef", "fedcba", 0),
        ("abcdef", "fedcba", 8),
        ("123", "321", 0),
        ("123", "321", 8),
        ("q", "q", 8),
        ("q", "q", 0),
        ("ab", "cd", 8),
    ]
    while len(cases) < 30:
        s = "".join(rng.choice("abc") for _ in range(rng.randint(0, 8)))
        t = "".join(rng.choice("abc") for _ in range(rng.randint(0, 8)))
        cases.append((s, t, rng.randint(0, 8)))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        s = "".join(rng.choice(string.ascii_lowercase) for _ in range(200000))
        t = "".join(rng.choice(string.ascii_lowercase) for _ in range(200000))
        cases.append((s, t, rng.randint(0, 8)))
    return cases
