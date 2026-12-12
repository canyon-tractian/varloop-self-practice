import random

SPEC = '''
subset_xor_target_prefix_count_v2(a, k, q, B)

Given a list a of n nonnegative integers, a nonnegative integer k, a nonnegative integer q, and a nonnegative integer B, count the prefixes of a of length at most k whose xor equals q plus their bounded prefix cost.

Definitions:
- Let m = min(n, k).
- For each prefix length i with 1 <= i <= m, let x_i be the xor of a[0], a[1], ..., a[i-1].
- Let c_i be the sum, over j < i, of popcount(a[j]), where popcount(x) is the number of 1 bits in the binary representation of x.
- The prefix is valid iff c_i <= B and x_i == q + c_i.
- Return the number of valid prefix lengths i.

Input limits:
- 0 <= n <= 60000.
- 0 <= k <= n + 2.
- 0 <= a[j] < 2^20.
- 0 <= q < 2^20.
- 0 <= B <= 100000.
- The solution must handle the largest sizes in about one second.

Worked example:
a = [1, 2, 3], k = 3, q = 1, B = 5
- i = 1: x = 1, c = 1, q + c = 2, invalid.
- i = 2: x = 1 xor 2 = 3, c = 1 + 1 = 2, q + c = 3, valid.
- i = 3: x = 1 xor 2 xor 3 = 0, c = 1 + 1 + 2 = 4, q + c = 5, invalid.
Return 1.
'''

ENTRY = "subset_xor_target_prefix_count_v2"


def brute(a, k, q, B):
    n = len(a)
    m = min(n, k)

    def popcount(x):
        return bin(x).count("1")

    count = 0
    for i in range(1, m + 1):
        x = 0
        c = 0
        for j in range(i):
            x ^= a[j]
            c += popcount(a[j])
        if c <= B and x == q + c:
            count += 1
    return count


def gen_small(rng):
    fixed = [
        ([], 0, 0, 0),
        ([], 5, 3, 2),
        ([0], 1, 0, 0),
        ([1], 1, 1, 1),
        ([1], 1, 2, 1),
        ([2], 1, 1, 1),
        ([3], 2, 3, 3),
        ([1, 2, 3], 3, 1, 5),
        ([1, 2, 3], 2, 3, 2),
        ([5, 6, 7], 3, 0, 10),
        ([8], 1, 8, 1),
        ([15], 1, 15, 4),
        ([0, 0, 0], 3, 0, 0),
        ([7], 0, 0, 0),
        ([9], 5, 9, 2),
        ([4, 4], 2, 0, 4),
        ([2, 2], 2, 0, 2),
        ([1, 1], 2, 0, 2),
    ]
    tuples = list(fixed)
    while len(tuples) < 30:
        n = rng.randint(0, 6)
        a = [rng.randint(0, 15) for _ in range(n)]
        k = rng.randint(0, n + 2)
        q = rng.randint(0, 20)
        B = rng.randint(0, 10)
        tuples.append((a, k, q, B))
    return tuples


def gen_large(rng):
    n = 60000
    tuples = []
    for B in (0, 5, 100):
        a = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        q = rng.randint(0, (1 << 20) - 1)
        k = n
        tuples.append((a, k, q, B))
    return tuples
