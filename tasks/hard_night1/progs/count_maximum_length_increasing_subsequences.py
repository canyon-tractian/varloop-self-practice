SPEC = '''
count_maximum_length_increasing_subsequences(nums)

Given a list `nums` of integers, return the number of subsequences whose length equals the length of a longest strictly increasing subsequence of `nums`.

Rules:
- A subsequence preserves the relative order of chosen elements and need not be contiguous.
- Strictly increasing means each chosen element is greater than the previous chosen element.
- Count subsequences by their chosen positions, not by distinct value sequences.
- The empty list has longest increasing subsequence length 0 and returns 1.
- Input size limits: `0 <= len(nums) <= 3000`; every integer value is between -10^9 and 10^9 inclusive.
- The solution must handle the largest allowed inputs in about a second.

Worked example:
`count_maximum_length_increasing_subsequences([1, 2, 2, 3]) == 2`
The longest increasing subsequence length is 3, attained by positions (0, 1, 3) and (0, 2, 3).
'''

ENTRY = "count_maximum_length_increasing_subsequences"

def brute(nums):
    import itertools
    n = len(nums)
    if n == 0:
        return 1
    best = 0
    for size in range(1, n + 1):
        found = False
        for idxs in itertools.combinations(range(n), size):
            vals = [nums[i] for i in idxs]
            if all(vals[k] < vals[k + 1] for k in range(size - 1)):
                found = True
                break
        if found:
            best = size
            break
    count = 0
    for idxs in itertools.combinations(range(n), best):
        vals = [nums[i] for i in idxs]
        if all(vals[k] < vals[k + 1] for k in range(best - 1)):
            count += 1
    return count

def gen_small(rng):
    cases = [
        ([],),
        ([0],),
        ([7],),
        ([1, 2, 3, 4],),
        ([4, 3, 2, 1],),
        ([1, 1, 1, 1],),
        ([2, 1, 2, 1, 2],),
        ([1, 2, 2, 3],),
        ([5, -5, 5, -5],),
        ([10**9, -10**9, 10**9 + 1],),
        ([-10**9, -10**9 - 1, 0],),
        ([3, 1, 2],),
        ([1, 3, 2, 4, 5],),
        ([2, 2, 1, 1, 3],),
        ([1, 1, 2, 2, 3, 3],),
        ([9, 8, 7, 6, 5, 4, 3, 2, 1],),
        ([0, 0, 0, 1, 1, 2],),
        ([4, 1, 3, 2, 5],),
    ]
    for _ in range(12):
        length = rng.randint(0, 7)
        nums = [rng.randint(-3, 4) for _ in range(length)]
        cases.append((nums,))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        nums = [rng.randint(-1000, 1000) for _ in range(3000)]
        cases.append((nums,))
    return cases
