SPEC = '''
minimum_xor_pair_count(nums, target)

Given a list `nums` of distinct nonnegative integers and a nonnegative integer `target`, count the number of unordered pairs of elements in `nums` whose bitwise XOR equals `target`.

Function signature:

    minimum_xor_pair_count(nums, target)

Return value:

    An integer: the number of unordered pairs `(i, j)` with `i < j` such that `nums[i] ^ nums[j] == target`.

Rules:

- `nums` contains distinct integers only.
- All integers in `nums` and `target` are nonnegative and less than 2**31.
- Pairs are unordered; each pair is counted once.
- The list may be empty or contain one element; return 0 in those cases.
- The solution must handle lists of length up to 200000 within about one second.

Worked example:

    nums = [1, 2, 3, 4, 5, 6]
    target = 3
    minimum_xor_pair_count(nums, target) == 2

    The matching pairs are (1, 2) and (5, 6).
'''

ENTRY = "minimum_xor_pair_count"

def brute(nums, target):
    count = 0
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if (nums[i] ^ nums[j]) == target:
                count += 1
    return count

def gen_small(rng):
    cases = [
        ([], 0),
        ([], 123456789),
        ([7], 7),
        ([7], 0),
        ([1], 1),
        ([1, 2], 3),
        ([1, 2, 3], 1),
        ([1, 2, 3, 4], 3),
        ([1, 2, 3, 4, 5, 6], 3),
        ([1, 2, 3, 4, 5, 6], 1),
        ([1, 2, 3, 4, 5, 6], 2),
        ([1, 2, 3, 4, 5, 6], 0),
        ([0, 1, 2, 3], 3),
        ([0, 1, 2, 3, 4], 4),
        ([8, 9, 10, 11], 3),
        ([2, 3, 4, 5], 1),
        ([2, 3, 4, 5], 7),
        ([1, 4, 5, 8], 5),
        ([1, 6, 7, 8], 7),
        ([1, 2, 4, 8], 0),
        ([1, 2, 4, 8], 15),
        ([1, 2, 4, 8], 3),
        ([1, 2, 4, 8], 6),
        ([1, 2, 4, 8], 9),
        ([1, 2, 4, 8], 10),
        ([1, 2, 4, 8], 12),
        ([1, 2, 4, 8], 14),
        ([1, 2, 4, 8], 7),
        ([2**31 - 1, 0], 2**31 - 1),
        ([2**31 - 1, 2**31 - 2], 3),
        ([2**31 - 1, 1], 2**31 - 2),
        ([2**31 - 1, 2**31 - 2, 3], 3),
    ]
    for _ in range(5):
        k = rng.randint(0, 6)
        nums = list(rng.sample(range(0, 12), k))
        cases.append((nums, rng.randrange(0, 16)))
    return cases

def gen_large(rng):
    return [
        (list(rng.sample(range(0, 40000000), 200000)), rng.randrange(0, 2**31)),
        (list(rng.sample(range(0, 40000000), 180000)), rng.randrange(0, 2**31)),
        (list(rng.sample(range(0, 40000000), 150000)), rng.randrange(0, 2**31)),
    ]
