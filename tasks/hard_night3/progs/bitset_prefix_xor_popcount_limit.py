import random

SPEC = '''
bitset_prefix_xor_popcount_limit(prefixes, queries, k)

You are given:
- prefixes: a list of n nonnegative integers, each at most 2**32 - 1.
- queries: a list of m nonnegative integers, each at most 2**32 - 1.
- k: a nonnegative integer.

For each query x in queries, count how many prefixes p in prefixes satisfy
popcount(p ^ x) <= k, where popcount(v) is the number of 1-bits in v.

Return a list of m integers, one count per query, in the same order as queries.

Input limits:
- 0 <= n <= 100000
- 0 <= m <= 10000
- 0 <= k <= 3
- all integers are 32-bit unsigned values

The solution must handle the largest sizes in about a second.

Worked example:
prefixes = [0, 3, 4]
queries = [3]
k = 1
Returns [1]
because p=3 gives 3 ^ 3 = 0 with popcount 0 <= 1; p=0 gives popcount(3)=2 > 1; p=4 gives popcount(7)=3 > 1.
'''

ENTRY = "bitset_prefix_xor_popcount_limit"


def brute(prefixes, queries, k):
    answers = []
    for x in queries:
        count = 0
        for p in prefixes:
            if (p ^ x).bit_count() <= k:
                count += 1
        answers.append(count)
    return answers


def gen_small(rng):
    cases = [
        ([], [], 0),
        ([], [5], 2),
        ([7], [], 1),
        ([7], [7], 0),
        ([7], [7], 1),
        ([7], [8], 1),
        ([0], [0], 0),
        ([0], [0], 1),
        ([0b1010], [0b0101], 2),
        ([0b1010], [0b0101], 4),
        ([1, 2, 3], [3], 1),
        ([5, 6, 7], [5], 1),
        ([0b1111], [0b0000], 4),
        ([0b1111], [0b0000], 3),
        ([0b1111], [0b1111], 0),
        ([0b1111], [0b1111], 1),
        ([0b1111], [0b1111], 2),
        ([0b1111], [0b1111], 3),
        ([0b1111], [0b1111], 4),
        ([0b1111], [0b1111], 5),
        ([0b1111], [0b1111], 6),
        ([0b1111], [0b1111], 7),
        ([0b1111], [0b1111], 8),
        ([0b1111], [0b1111], 9),
        ([0b1111], [0b1111], 10),
        ([0b1111], [0b1111], 11),
        ([0b1111], [0b1111], 12),
        ([0b1111], [0b1111], 13),
        ([0b1111], [0b1111], 14),
        ([0b1111], [0b1111], 15),
        ([0b1111], [0b1111], 16),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        m = rng.randint(0, 4)
        k = rng.randint(0, 4)
        prefixes = [rng.getrandbits(4) for _ in range(n)]
        queries = [rng.getrandbits(4) for _ in range(m)]
        cases.append((prefixes, queries, k))
    return cases


def gen_large(rng):
    return [
        (
            [rng.getrandbits(32) for _ in range(100000)],
            [rng.getrandbits(32) for _ in range(10000)],
            3,
        ),
        (
            [rng.getrandbits(32) for _ in range(100000)],
            [rng.getrandbits(32) for _ in range(10000)],
            0,
        ),
        (
            [rng.getrandbits(32) for _ in range(100000)],
            [rng.getrandbits(32) for _ in range(10000)],
            1,
        ),
    ]
