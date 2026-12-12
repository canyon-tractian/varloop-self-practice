SPEC = '''
minimum_nonconstant_xor_pair_count_under_sum_budget(values, low, high, k)

Count unordered pairs i < j such that all of the following hold:
- values[i] + values[j] is in the inclusive range [low, high];
- values[i] XOR values[j] is nonzero;
- the low k bits of values[i] and values[j] are equal, equivalently (values[i] XOR values[j]) is divisible by 2^k.

Return the number of such pairs as a Python integer.

Input limits:
- values is a list of n integers, 0 <= n <= 100000.
- 0 <= values[i] < 2^32.
- low and high are integers with 0 <= low <= high <= 2^33.
- k is an integer with 0 <= k <= 8.
- The largest inputs must be handled in about a second.

Worked example:
values = [1, 3, 5, 6]
low = 4
high = 8
k = 1
returns 3

The qualifying pairs are (1, 3), (1, 5), and (3, 5).
'''

ENTRY = "minimum_nonconstant_xor_pair_count_under_sum_budget"


def brute(values, low, high, k):
    n = len(values)
    mask = (1 << k) - 1
    count = 0
    for i in range(n):
        a = values[i]
        for j in range(i + 1, n):
            b = values[j]
            s = a + b
            if s < low or s > high:
                continue
            x = a ^ b
            if x == 0:
                continue
            if (x & mask) != 0:
                continue
            count += 1
    return count


def gen_small(rng):
    return [
        ([], 0, 10, 0),
        ([5], 0, 10, 0),
        ([5], 10, 10, 0),
        ([0, 0], 0, 0, 0),
        ([0, 0], 0, 0, 8),
        ([1, 3], 4, 4, 1),
        ([1, 5], 6, 6, 1),
        ([1, 6], 7, 7, 1),
        ([3, 5], 8, 8, 1),
        ([3, 6], 9, 9, 1),
        ([5, 6], 11, 11, 1),
        ([1, 3, 5, 6], 4, 8, 1),
        ([2, 2, 2], 4, 4, 1),
        ([2, 6], 8, 8, 1),
        ([2, 3], 5, 5, 1),
        ([4, 12], 16, 16, 2),
        ([4, 6], 10, 10, 2),
        ([8, 8, 8, 8], 16, 16, 3),
        ([8, 24], 32, 32, 3),
        ([1, 1, 2, 2], 3, 3, 0),
        ([7, 7, 7], 14, 14, 2),
        ([0, 0, 0, 0], 0, 0, 8),
        ([2 ** 32 - 1, 2 ** 32 - 1], 2 ** 33 - 2, 2 ** 33 - 2, 8),
        ([2 ** 32 - 1, 1], 2 ** 32, 2 ** 32, 0),
        ([5, 5, 10], 15, 15, 0),
        ([9, 9, 18], 27, 27, 0),
        ([3, 7, 11, 13], 10, 20, 1),
    ]


def gen_large(rng):
    cases = []
    for k in (8, 4, 0):
        n = 100000
        values = [rng.randrange(0, 1 << 32) for _ in range(n)]
        low = (1 << 32) - (1 << 20)
        high = (1 << 32) + (1 << 20)
        cases.append((values, low, high, k))
    return cases
