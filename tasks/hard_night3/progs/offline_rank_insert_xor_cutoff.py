import random

SPEC = '''offline_rank_insert_xor_cutoff(values, thresholds)

Given two lists values and thresholds of equal length n, process the insertions in order. For each position i (0-based), count how many earlier positions j < i satisfy (values[i] ^ values[j]) < thresholds[i]. Return a list of n integers: out[i] is that count.

Rules:
- values and thresholds are lists of nonnegative integers.
- 0 <= n <= 30000.
- 0 <= values[i] < 2**20 and 0 <= thresholds[i] < 2**20.
- The xor is bitwise xor of the two integers.
- Return exactly a list of n Python ints.
- The solution must handle the largest sizes in about a second.

Worked example:
values = [1, 2, 3]
thresholds = [1, 2, 3]
out = [0, 0, 2]
Explanation: position 0 has no prior elements. Position 1: 2 ^ 1 = 3, not < 2, so count 0. Position 2: 3 ^ 1 = 2 < 3 and 3 ^ 2 = 1 < 3, so count 2.
'''

ENTRY = "offline_rank_insert_xor_cutoff"

def brute(values, thresholds):
    n = len(values)
    out = []
    for i in range(n):
        cnt = 0
        for j in range(i):
            if (values[i] ^ values[j]) < thresholds[i]:
                cnt += 1
        out.append(cnt)
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([7], [10]),
        ([5, 5, 5], [0, 1, 10]),
        ([0, 1, 2, 3], [0, 1, 2, 3]),
        ([2**31 - 1, 2**31 - 1], [2**32 - 1, 0]),
        ([9, 9, 9, 9], [0, 0, 0, 0]),
        ([1, 2, 4, 8], [7, 7, 7, 7]),
        ([3, 1, 2], [2, 2, 2]),
    ]
    for _ in range(35):
        n = rng.randint(0, 6)
        values = [rng.randint(0, 15) for _ in range(n)]
        thresholds = [rng.randint(0, 20) for _ in range(n)]
        cases.append((values, thresholds))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 30000
        values = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        thresholds = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        cases.append((values, thresholds))
    return cases
