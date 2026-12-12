SPEC = '''
Given a list `a` of integers, find the maximum sum of a nonempty contiguous subarray that is a signed staircase.

A subarray is a signed staircase iff:
- it has length at least 2;
- every adjacent difference is nonzero;
- the signs of adjacent differences alternate, so no two consecutive differences have the same sign;
- the absolute values of adjacent differences strictly increase from one difference to the next;
- all elements are distinct, so no integer level is attained more than once.

Return the maximum sum over all signed staircase subarrays. Return None if there is no such subarray.

Input: `a` has length n, 0 <= n <= 200000. Values are integers with absolute value at most 10^12. Subarray sums may exceed 64-bit range, so use arbitrary precision. The solution must handle n = 200000 in about one second.

Example: signed_staircase_max_subrange_sum([0, 1, -1, 2]) returns 2. The subarray [0, 1, -1, 2] has differences 1, -2, 3: signs +, -, + alternate, absolute differences 1, 2, 3 strictly increase, elements are distinct, and the sum is 2.
'''

ENTRY = "signed_staircase_max_subrange_sum"


def brute(a):
    n = len(a)
    best = None
    for i in range(n):
        for j in range(i + 2, n + 1):
            sub = a[i:j]
            if len(set(sub)) != len(sub):
                continue
            signs = []
            absdiffs = []
            ok = True
            for k in range(len(sub) - 1):
                d = sub[k + 1] - sub[k]
                if d == 0:
                    ok = False
                    break
                signs.append(1 if d > 0 else -1)
                absdiffs.append(abs(d))
            if not ok:
                continue
            for k in range(1, len(signs)):
                if signs[k] == signs[k - 1]:
                    ok = False
                    break
            if not ok:
                continue
            for k in range(1, len(absdiffs)):
                if not (absdiffs[k] > absdiffs[k - 1]):
                    ok = False
                    break
            if not ok:
                continue
            s = sum(sub)
            if best is None or s > best:
                best = s
    return best


def gen_small(rng):
    return [
        ([],),
        ([7],),
        ([3, 4],),
        ([3, 3],),
        ([1, 2, 3],),
        ([1, 2, 1],),
        ([0, 1, -1],),
        ([0, -1, 1],),
        ([0, 1, -1, 2],),
        ([0, -1, 1, -2],),
        ([0, 1, -1, 2, -2],),
        ([0, 1, -1, 2, -2, 3],),
        ([0, 1, -1, 2, -2, 3, -3],),
        ([0, 1, -1, 2, -2, 3, -3, 4],),
        ([0, 5, 2, 3],),
        ([-10**9, -10**9 + 1],),
        ([10**9, 10**9 - 1],),
        ([5, 4, 6],),
        ([5, 4, 3],),
        ([5, 4, 6, 5],),
        ([5, 4, 6, 7],),
        ([5, 4, 6, 3],),
        ([1, 3, 2, 4],),
        ([1, 4, 2, 5],),
        ([1, 4, 2, 6],),
        ([2, 1, 3, 0],),
        ([2, 1, 3, 0, 4],),
        ([0, 1, -1, 1],),
        ([1, 2, 3, 4, 5],),
        ([5, 4, 6, 3, 7],),
    ]


def gen_large(rng):
    n = 200000
    a1 = [0]
    for k in range(1, n):
        diff = k if k % 2 == 1 else -k
        a1.append(a1[-1] + diff)
    a2 = [5]
    for k in range(1, n):
        diff = -k if k % 2 == 1 else k
        a2.append(a2[-1] + diff)
    a3 = [1000]
    for k in range(1, n):
        diff = (k + 9) if k % 2 == 1 else -(k + 9)
        a3.append(a3[-1] + diff)
    return [(a1,), (a2,), (a3,)]
