import random

SPEC = '''
sliding_window_min_xor_balanced_substring(s)

Given a string s consisting only of lowercase ASCII letters, define the xor-depth of a character c as follows: let v = ord(c) - ord('a') + 1, and let xor_depth(c) be the number of trailing zeros in the binary representation of v (equivalently, the exponent of the largest power of two dividing v). For example, xor_depth('a') = 0, xor_depth('b') = 1, xor_depth('d') = 2, xor_depth('h') = 3, xor_depth('p') = 4.

Find the minimum length m of a nonempty contiguous substring of s such that the bitwise XOR of xor_depth(c) over all characters c in that substring is 0. Return m. If no nonempty contiguous substring has XOR 0, return -1.

Input limits: 0 <= len(s) <= 200000. The solution must handle the largest inputs in about one second.

Worked example:
sliding_window_min_xor_balanced_substring('bdd') == 2
because xor_depth('b') = 1, xor_depth('d') = 2, xor_depth('d') = 2; the substring 'dd' has XOR 2 ^ 2 = 0, and no length-1 substring has XOR 0.
'''

ENTRY = "sliding_window_min_xor_balanced_substring"


def brute(s):
    def xor_depth(c):
        v = ord(c) - ord('a') + 1
        depth = 0
        while v % 2 == 0:
            depth += 1
            v //= 2
        return depth

    n = len(s)
    best = None
    for left in range(n):
        acc = 0
        for right in range(left, n):
            acc ^= xor_depth(s[right])
            if acc == 0:
                length = right - left + 1
                if best is None or length < best:
                    best = length
    if best is None:
        return -1
    return best


def gen_small(rng):
    strings = [
        '', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i',
        'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's',
        't', 'u', 'v', 'w', 'x', 'y', 'z',
        'bb', 'bbb', 'ddd', 'bdd', 'bd', 'bdb', 'ab', 'aa', 'ba', 'dd'
    ]
    return [(s,) for s in strings]


def gen_large(rng):
    random_s = ''.join(rng.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(200000))
    return [
        ('b' * 200000,),
        (random_s,),
        ('ab' * 100000,),
    ]
