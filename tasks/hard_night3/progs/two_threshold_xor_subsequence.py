import random
import itertools

SPEC = '''
two_threshold_xor_subsequence(nums, low, high)

Given a list nums of integers and two nonnegative integers low and high,
find the length of the longest subsequence s of nums satisfying both xor-bound
constraints and one linear-order constraint.

Rules:
- A subsequence preserves the relative order of its elements.
- Linear-order constraint: s must be nondecreasing, i.e. if s = [v1, ..., vk],
  then v1 <= v2 <= ... <= vk.
- Two xor-bound constraints: xor(s) must satisfy low <= xor(s) <= high.
  The xor of an empty subsequence is 0.
- Return the length of the longest valid subsequence as an integer.

Input limits:
- 0 <= len(nums) <= 5000.
- 0 <= nums[i] <= 15.
- 0 <= low <= high <= 15.
- The solution must handle the largest sizes in about one second.

Worked example:
two_threshold_xor_subsequence([1, 2, 3], 0, 2) == 3
because [1, 2, 3] is nondecreasing and 1 xor 2 xor 3 == 0, which is within [0, 2].
'''

ENTRY = "two_threshold_xor_subsequence"


def brute(nums, low, high):
    best = 0
    n = len(nums)
    for size in range(0, n + 1):
        found = False
        for idxs in itertools.combinations(range(n), size):
            s = [nums[i] for i in idxs]
            if any(s[i] > s[i + 1] for i in range(len(s) - 1)):
                continue
            x = 0
            for v in s:
                x ^= v
            if low <= x <= high:
                found = True
                break
        if found:
            best = size
        else:
            break
    return best


def gen_small(rng):
    cases = [
        ([], 0, 15),
        ([5], 0, 15),
        ([5], 6, 15),
        ([0], 0, 0),
        ([15], 15, 15),
        ([3, 3, 3], 0, 15),
        ([1, 2, 3], 0, 2),
        ([3, 2, 1], 0, 15),
        ([1, 1, 2], 1, 2),
        ([7, 7, 7, 7], 7, 7),
        ([0, 0, 0, 0], 0, 0),
        ([15, 15, 15], 15, 15),
        ([2, 4, 6, 8], 0, 15),
        ([4, 2, 6], 0, 15),
        ([1, 2, 3, 4], 3, 3),
        ([5, 5, 1], 0, 15),
        ([9, 9, 9, 9, 9], 9, 9),
        ([0, 1, 2, 3, 4, 5], 0, 15),
        ([6, 6, 6, 6, 6, 6], 6, 6),
        ([1, 3, 5, 7, 9], 0, 15),
        ([2, 2, 2, 2, 2], 2, 2),
        ([8, 8, 8, 8, 8, 8], 8, 8),
        ([4, 4, 4, 4, 4, 4, 4], 4, 4),
        ([1, 2, 3, 4, 5, 6], 0, 15),
        ([7, 7, 7, 7, 7, 7, 7], 7, 7),
    ]
    for _ in range(12):
        n = rng.randint(0, 7)
        nums = [rng.randint(0, 15) for _ in range(n)]
        low = rng.randint(0, 15)
        high = rng.randint(low, 15)
        cases.append((nums, low, high))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 5000
        nums = [rng.randint(0, 15) for _ in range(n)]
        low = rng.randint(0, 15)
        high = rng.randint(low, 15)
        cases.append((nums, low, high))
    return cases
