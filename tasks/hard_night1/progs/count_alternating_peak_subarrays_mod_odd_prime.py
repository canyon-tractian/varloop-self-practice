import random

SPEC = '''
Count integer circular subarrays whose entries strictly alternate rise/fall at every internal position and whose sum has prescribed residue modulo an odd prime.

Function signature:
    count_alternating_peak_subarrays_mod_odd_prime(a, p, target)

Input:
    a: list of n integers, -10^9 <= a[i] <= 10^9.
    p: odd prime, 3 <= p <= 999983.
    target: integer with 0 <= target < p.

Definitions:
    Positions are modulo n. A circular subarray is determined by a start s in [0, n-1] and length L with 1 <= L <= n.
    For L < n, each (s, L) is a distinct circular subarray: a[s], a[s+1], ..., a[s+L-1], indices modulo n.
    For L = n, the whole circular array is counted once, using the fixed order a[0], a[1], ..., a[n-1].
    For n = 0, there are no subarrays.

    A subarray x_1, ..., x_L is alternating if, for every internal position i = 2, ..., L-1, the triple (x_{i-1}, x_i, x_{i+1}) is either:
        a strict peak: x_{i-1} < x_i > x_{i+1}, or
        a strict valley: x_{i-1} > x_i < x_{i+1},
    and the peak/valley type alternates between consecutive internal positions: peak, valley, peak, valley, ... or valley, peak, valley, peak, ....
    Subarrays of length 1 or 2 are always alternating. Ties are never strict peak/valley.

Return value:
    The number of circular subarrays that are alternating and satisfy sum(x_1, ..., x_L) % p == target.

Constraints:
    0 <= n <= 3000.
    The solution must handle n = 3000 in about one second.

Worked example:
    count_alternating_peak_subarrays_mod_odd_prime([1, 3, 2, 4], 5, 0) == 3
    The counted subarrays are [3, 2], [4, 1] (wrapping around the circle), and the full array [1, 3, 2, 4].
'''

ENTRY = "count_alternating_peak_subarrays_mod_odd_prime"

def brute(a, p, target):
    n = len(a)
    if n == 0:
        return 0
    total = 0
    for length in range(1, n + 1):
        start_iter = (0,) if length == n else range(n)
        for start in start_iter:
            x = [a[(start + j) % n] for j in range(length)]
            ok = True
            previous_type = None
            for i in range(1, length - 1):
                left = x[i - 1]
                mid = x[i]
                right = x[i + 1]
                if left < mid and mid > right:
                    kind = 0  # peak
                elif left > mid and mid < right:
                    kind = 1  # valley
                else:
                    ok = False
                    break
                if previous_type is not None and kind == previous_type:
                    ok = False
                    break
                previous_type = kind
            if not ok:
                continue
            if sum(x) % p == target:
                total += 1
    return total

def gen_small(rng):
    return [
        ([], 3, 0),
        ([0], 3, 0),
        ([7], 5, 2),
        ([7], 5, 3),
        ([1, 2], 5, 3),
        ([2, 2], 5, 4),
        ([1, 2, 1], 5, 4),
        ([1, 2, 3], 5, 1),
        ([3, 1, 2], 5, 1),
        ([5, 1, 4, 1, 5], 7, 0),
        ([10 ** 9, -10 ** 9, 10 ** 9], 7, 0),
        ([-10 ** 9, -10 ** 9, -10 ** 9], 11, 0),
        ([10 ** 9, 10 ** 9, 10 ** 9], 13, 0),
        ([1, 2, 3, 4], 7, 3),
        ([4, 3, 2, 1], 7, 3),
        ([1, 3, 2, 4], 5, 0),
        ([1, 3, 2, 4], 5, 1),
        ([2, 1, 3, 1, 2], 7, 2),
        ([1, 2, 2, 1], 7, 6),
        ([1, 2, 3, 2, 1], 11, 9),
        ([3, 2, 1, 2, 3], 11, 0),
        ([1, 2, 3, 4, 5], 13, 2),
        ([5, 4, 3, 2, 1], 13, 2),
        ([2, 4, 1, 3, 5], 17, 15),
        ([1, 1, 2, 2, 1], 19, 7),
        ([7, 7, 7, 7], 23, 5),
        ([100, 200, 300, 400], 29, 14),
        ([-5, 10, -15, 20], 31, 10),
        ([1, -1, 1, -1], 3, 0),
        ([2, -2, 2, -2], 5, 0),
    ]

def gen_large(rng):
    p = 999983
    result = []
    for _ in range(3):
        n = 3000
        a = [rng.randint(-10 ** 9, 10 ** 9) for _ in range(n)]
        target = rng.randrange(p)
        result.append((a, p, target))
    return result
