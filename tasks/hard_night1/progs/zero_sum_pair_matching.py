SPEC = '''
zero_sum_pair_matching: given a multiset of signed integers, determine feasibility and the maximum number of pairs that can be matched so each pair sums to zero, handling multiplicities.

Function signature:
    zero_sum_pair_matching(values)

`values` is a list of integers. A pair is two distinct elements of the multiset whose sum is exactly 0. Each element may be used at most once. Zeros may pair only with zeros. Nonzero elements may pair only with their exact negative. Multiplicities are handled by counting available copies.

Return value:
    A tuple `(max_pairs, leftover_count)` where `max_pairs` is the maximum possible number of disjoint zero-sum pairs and `leftover_count` is the number of elements not used in an optimal matching. The input is feasible (all elements can be paired) iff `leftover_count == 0`.

Input limits:
    0 <= len(values) <= 200000.
    Every value is an integer in [-1000000000, 1000000000].
    The solution must handle the largest sizes in about a second.

Worked example:
    zero_sum_pair_matching([1, -1, 2, -2, 3]) -> (2, 1)
    Explanation: pair (1, -1) and (2, -2); the element 3 cannot be paired, so max_pairs is 2 and leftover_count is 1.
'''

ENTRY = "zero_sum_pair_matching"


def brute(values):
    vals = list(values)
    n = len(vals)
    used = [False] * n
    best = 0

    def rec(count):
        nonlocal best
        i = -1
        for j in range(n):
            if not used[j]:
                i = j
                break
        if i == -1:
            if count > best:
                best = count
            return
        used[i] = True
        rec(count)
        used[i] = False
        for j in range(i + 1, n):
            if used[j]:
                continue
            if vals[i] + vals[j] == 0:
                used[i] = True
                used[j] = True
                rec(count + 1)
                used[i] = False
                used[j] = False

    rec(0)
    return (best, n - 2 * best)


def gen_small(rng):
    cases = [
        [],
        [0],
        [0, 0],
        [0, 0, 0],
        [0, 0, 0, 0],
        [1],
        [1, -1],
        [1, 1, -1, -1],
        [1, 2, -1, -2],
        [1, 2, -2],
        [5, -5, 5, -5, 5, -5],
        [3, -3, 3, -3, 3],
        [10, -10, 20, -20, 30, -30, 40],
        [7, -7, 7, -7, 7, -7, 7, -7],
        [-2, 2, -2, 2, -2, 2],
        [4, -4, 4, 4, -4, -4],
        [100, -100, 100, 100, -100],
        [-50, 50, -50, 50, -50],
        [0, 1, -1, 0, 0],
        [2, -2, 2, -2, 2, -2],
        [8, -8, 8, -8, 8, -8, 8, -8],
        [6, -6, 6, 6, -6, -6, 6, -6],
        [9, -9, 9, 9, -9, -9, 9],
        [-1, 1, -1, 1, -1, 1, -1, 1],
        [0, 0, 1, -1, 2, -2],
        [3, -3, 3, -3, 3, -3, 3, -3],
        [-4, 4, -4, 4, -4, 4, -4, 4],
        [1, -1, 1, -1, 1, -1, 1, -1],
    ]
    return [(list(case),) for case in cases]


def gen_large(rng):
    pairs = []
    for i in range(100000):
        v = i + 1
        pairs.append(v)
        pairs.append(-v)
    rng.shuffle(pairs)

    mixed = []
    for i in range(99999):
        v = i + 1
        mixed.append(v)
        mixed.append(-v)
    mixed.append(123456789)
    mixed.append(-987654321)
    rng.shuffle(mixed)

    zeros = [0] * 100000
    for i in range(50000):
        v = i + 1
        zeros.append(v)
        zeros.append(-v)
    rng.shuffle(zeros)

    return [(pairs,), (mixed,), (zeros,)]
