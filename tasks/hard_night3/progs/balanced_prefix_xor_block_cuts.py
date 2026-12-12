import random

SPEC = '''
balanced_prefix_xor_block_cuts(a, b)

Given a list a of n nonnegative integers and an integer b, partition a into the minimum number of consecutive nonempty blocks.

Rules:
- Every element of a is a 4-bit integer, 0 <= a[i] <= 15.
- 0 <= b <= 4.
- The xor of a block is the bitwise xor of its elements.
- The contribution of a block is the sum of its elements.
- The global balance parity is (sum of all elements of a) mod 2.
- Every block must satisfy: (xor of block has exactly b set bits) and (contribution of block has the same parity as the global balance parity).
- Return the minimum number of blocks, or -1 if no such partition exists.
- For an empty array, return 0.

Input size limits: n up to 2000. The solution must handle the largest sizes in about a second.

Worked example:
balanced_prefix_xor_block_cuts([2, 3], 1) == 1
because 2 xor 3 == 1 has exactly one set bit, the sum is 5, and 5 mod 2 == 1, matching the global balance parity.
'''

ENTRY = "balanced_prefix_xor_block_cuts"


def brute(a, b):
    n = len(a)
    if n == 0:
        return 0
    total_parity = sum(a) % 2

    def valid_block(i, j):
        x = 0
        s = 0
        for k in range(i, j):
            x ^= a[k]
            s += a[k]
        return bin(x).count("1") == b and (s % 2) == total_parity

    def rec(i):
        if i == n:
            return 0
        best = None
        for j in range(i + 1, n + 1):
            if valid_block(i, j):
                rest = rec(j)
                if rest is not None:
                    cand = 1 + rest
                    if best is None or cand < best:
                        best = cand
        return best

    ans = rec(0)
    return -1 if ans is None else ans


def gen_small(rng):
    cases = [
        ([], 0),
        ([], 4),
        ([0], 0),
        ([15], 4),
        ([1], 1),
        ([1], 0),
        ([1, 1], 0),
        ([1, 1], 1),
        ([2, 3], 1),
        ([1, 2, 3], 2),
        ([5, 5, 6], 1),
        ([7, 8, 9, 10], 3),
        ([0, 0, 0, 0], 0),
        ([15, 15, 15, 15], 4),
        ([3, 3, 3], 2),
    ]
    while len(cases) < 28:
        n = rng.randint(0, 6)
        a = [rng.randint(0, 15) for _ in range(n)]
        b = rng.randint(0, 4)
        cases.append((a, b))
    return cases


def gen_large(rng):
    cases = []
    for b in (1, 2, 3):
        a = [rng.randint(0, 15) for _ in range(2000)]
        cases.append((a, b))
    return cases
