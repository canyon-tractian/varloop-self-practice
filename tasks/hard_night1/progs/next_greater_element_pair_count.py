SPEC = '''
Task: next_greater_element_pair_count

Signature:
    next_greater_element_pair_count(nums: list[int]) -> int

Definition:
    For each index i in [0, len(nums)), find the smallest index j > i such that nums[j] > nums[i].
    If such a j exists, the pair (i, j) is a next-greater pair and contributes 1.
    Equal elements are not greater, so ties do not create a next-greater pair.
    Return the total number of such pairs across all indices i.

Rules:
    - nums may be empty.
    - 0 <= len(nums) <= 200000.
    - -1000000000 <= nums[i] <= 1000000000.
    - The solution must handle the largest inputs in about one second.
    - Return only an int.

Worked example:
    nums = [2, 1, 2, 4, 3]
    next greater element for index 0 is index 3 (4 > 2)
    next greater element for index 1 is index 2 (2 > 1)
    next greater element for index 2 is index 3 (4 > 2)
    index 3 has no next greater element
    index 4 has no next greater element
    return 3
'''

ENTRY = "next_greater_element_pair_count"

def brute(nums):
    n = len(nums)
    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            if nums[j] > nums[i]:
                count += 1
                break
    return count

def gen_small(rng):
    cases = [
        [],
        [5],
        [1, 2, 3, 4],
        [4, 3, 2, 1],
        [2, 2, 2],
        [1, 1, 2],
        [2, 1, 2, 4, 3],
        [5, 4, 3, 2, 1, 6],
        [3, 1, 2],
        [1, 3, 2, 4],
        [7, 7, 8, 8, 9],
        [-5, -1, -3, 10],
        [10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
        [1, 2, 1, 2, 1, 2],
        [9, 8, 7, 6, 5, 4, 3, 2, 1, 0],
        [0, 0, 0, 1, 1, 2],
        [4, 1, 3, 2, 5],
        [2, 2, 1, 2, 1, 2],
        [100, 1, 2, 3, 4, 5],
        [-100, -99, -98, -97],
        [5, 5, 5, 5, 6],
        [6, 5, 5, 5, 5],
        [3, 3, 1, 1, 2, 2],
        [8, 7, 6, 5, 4, 3, 2, 1, 9],
        [1, 1, 1, 1, 1, 2],
        [2, 1, 1, 1, 1, 1],
    ]
    while len(cases) < 30:
        n = rng.randint(0, 12)
        cases.append([rng.randint(-5, 5) for _ in range(n)])
    return [(case,) for case in cases]

def gen_large(rng):
    n = 200000
    increasing = list(range(n))
    decreasing = list(range(n, 0, -1))
    random_case = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
    return [(increasing,), (decreasing,), (random_case,)]
