import random

SPEC = '''
bitset_rotation_necklace_xor_count(n, p, target, max_weight)

Return the number of distinct binary necklaces of fixed length n whose every
cyclic rotation has the XOR of its first p bits equal to target, and whose
weight (number of 1 bits) is at most max_weight.

Definitions:
- A binary string of length n is a list s[0..n-1] of bits.
- A rotation of s by i positions is r_i = s[i:] + s[:i], for i = 0..n-1.
- The xor-prefix of a rotation r is xor(r[0], r[1], ..., r[p-1]), a bit in {0, 1}.
- A necklace is an equivalence class of binary strings under cyclic rotation.
- The weight of a string is the number of 1 bits.

Rules:
- 1 <= n <= 24.
- 1 <= p <= n.
- target is 0 or 1.
- 0 <= max_weight <= n.
- A string is valid iff, for every i in 0..n-1, xor-prefix(r_i) == target, and weight(s) <= max_weight.
- Count distinct necklaces represented by valid strings.

Input size limits:
- The solution must handle the largest sizes in about one second.
- n may be as large as 24.

Worked example:
bitset_rotation_necklace_xor_count(4, 2, 1, 2) == 1
Reason: the condition forces adjacent cyclic bits to differ, so the only valid strings are 0101 and 1010. They are rotations of each other, have weight 2, and therefore represent exactly one necklace.
'''

ENTRY = "bitset_rotation_necklace_xor_count"


def brute(n, p, target, max_weight):
    valid_keys = set()
    for mask in range(1 << n):
        s = [(mask >> i) & 1 for i in range(n)]
        if sum(s) > max_weight:
            continue
        rotations = [tuple(s[i:] + s[:i]) for i in range(n)]
        ok = True
        for r in rotations:
            x = 0
            for j in range(p):
                x ^= r[j]
            if x != target:
                ok = False
                break
        if ok:
            valid_keys.add(min(rotations))
    return len(valid_keys)


def gen_small(rng):
    small = [
        (1, 1, 0, 0),
        (1, 1, 1, 1),
        (1, 1, 1, 0),
        (2, 1, 0, 2),
        (2, 1, 1, 1),
        (2, 2, 0, 2),
        (2, 2, 1, 1),
        (3, 1, 0, 3),
        (3, 1, 1, 1),
        (3, 2, 0, 3),
        (3, 2, 1, 2),
        (3, 3, 0, 3),
        (3, 3, 1, 2),
        (4, 2, 1, 2),
        (4, 2, 0, 0),
        (4, 2, 0, 4),
        (5, 2, 1, 5),
        (5, 3, 0, 2),
        (5, 3, 1, 4),
        (5, 5, 1, 5),
        (5, 1, 1, 5),
        (4, 3, 1, 4),
        (4, 1, 0, 4),
        (2, 2, 1, 0),
        (3, 2, 1, 1),
        (5, 4, 0, 3),
        (4, 4, 0, 4),
        (5, 5, 0, 5),
        (4, 2, 1, 1),
        (3, 3, 1, 3),
    ]
    for _ in range(12):
        n = rng.randint(1, 5)
        p = rng.randint(1, n)
        target = rng.randint(0, 1)
        max_weight = rng.randint(0, n)
        small.append((n, p, target, max_weight))
    return small


def gen_large(rng):
    return [
        (24, 5, 1, 12),
        (24, 7, 0, 10),
        (24, 12, 1, 24),
    ]
