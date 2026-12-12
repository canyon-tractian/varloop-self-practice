SPEC = '''
longest_rise_fall_subarray(a)

Given a list `a` of integers, find the length of the longest contiguous subarray whose values strictly increase up to a peak and then strictly decrease.

Rules:
- A subarray must have length at least 3.
- There must be at least one element before the peak, at least the peak element, and at least one element after the peak.
- All adjacent pairs before the peak must satisfy `left < right`.
- All adjacent pairs from the peak onward must satisfy `left > right`.
- Ties are not allowed inside either phase.
- Return the length of the longest valid subarray.
- Return `0` if no valid subarray exists.

Input limits:
- `0 <= len(a) <= 150000`
- every value is an integer between `-1000000000` and `1000000000`
- the solution must handle the largest inputs in about one second

Worked example:
- `a = [1, 2, 3, 2, 1]`
- the whole subarray is valid: `1 < 2 < 3 > 2 > 1`
- return `5`
'''

ENTRY = "longest_rise_fall_subarray"


def brute(a):
    n = len(a)
    best = 0
    for l in range(n):
        for r in range(l, n):
            b = a[l:r + 1]
            m = len(b)
            if m < 3:
                continue
            found = False
            for p in range(1, m - 1):
                left_ok = True
                for i in range(p):
                    if not (b[i] < b[i + 1]):
                        left_ok = False
                        break
                if not left_ok:
                    continue
                right_ok = True
                for i in range(p, m - 1):
                    if not (b[i] > b[i + 1]):
                        right_ok = False
                        break
                if right_ok:
                    found = True
                    break
            if found:
                best = max(best, m)
    return best


def gen_small(rng):
    return [
        ([],),
        ([7],),
        ([3, 9],),
        ([9, 3],),
        ([1, 2, 3],),
        ([3, 2, 1],),
        ([1, 2, 3, 2, 1],),
        ([5, 1, 2],),
        ([1, 3, 2],),
        ([2, 1, 3],),
        ([1, 2, 2, 1],),
        ([1, 2, 3, 3, 2, 1],),
        ([1, 2, 3, 4, 3, 2, 1],),
        ([4, 3, 2, 1, 2, 3, 4],),
        ([1, 5, 3, 4, 2],),
        ([10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10],),
        ([1, 2, 3, 2, 1, 0, 1, 2, 3, 2, 1],),
        ([5, 4, 3, 2, 1, 2, 3, 4, 5],),
        ([1, 2, 3, 4, 5, 4, 3, 2, 1, 0, 1],),
        ([2, 1, 2, 3, 2, 1],),
        ([1, 2, 3, 2, 3, 2, 1],),
        ([9, 8, 7, 6, 5, 4, 3, 2, 1],),
        ([-5, -3, -1, -2, -4],),
        ([1000000000, 999999999, 999999998],),
        ([-1000000000, -999999999, -1000000001],),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1],),
        ([3, 1, 2, 4, 1, 5, 2],),
        ([1, 2, 1, 3, 2, 4, 3],),
        ([1, 2, 3, 2, 1, 2, 3, 2, 1],),
        ([7, 7, 7, 7, 7],),
    ]


def gen_large(rng):
    left = list(range(75000))
    right = list(range(74998, -2, -1))
    increasing = list(range(150000))
    random_values = [rng.randint(-1000000, 1000000) for _ in range(150000)]
    return [
        (left + right,),
        (increasing,),
        (random_values,),
    ]
