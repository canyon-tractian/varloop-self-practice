SPEC = '''
min_rotation_keep_sorted_pairs(nums) -> int

The elements of nums are arranged in a circle in their original order. You may delete elements; the remaining elements keep their cyclic order. The remaining cyclic order is acceptable if there is a starting point such that traversing the remaining elements from that point in cyclic order produces a nondecreasing sequence. Equivalently, around the remaining circle there is at most one adjacent pair where the next element is smaller than the current element.

Return the minimum number of elements that must be deleted.

Constraints:
- 0 <= len(nums) <= 2000
- -10^9 <= nums[i] <= 10^9
- The solution must handle the largest sizes in about a second.
- If nums is empty, return 0.

Worked example:
min_rotation_keep_sorted_pairs([2, 1, 3]) == 1
One element can be deleted, for example delete 1, leaving 2 and 3 in cyclic order; zero deletions are not enough.
'''

ENTRY = "min_rotation_keep_sorted_pairs"


def brute(nums):
    n = len(nums)
    if n == 0:
        return 0
    best_kept = 0
    for mask in range(1, 1 << n):
        kept = [i for i in range(n) if (mask >> i) & 1]
        b = [nums[i] for i in kept]
        m = len(b)
        descents = 0
        for i in range(m):
            if b[(i + 1) % m] < b[i]:
                descents += 1
                if descents > 1:
                    break
        if descents <= 1 and m > best_kept:
            best_kept = m
    return n - best_kept


def gen_small(rng):
    cases = [
        [],
        [7],
        [5, 5, 5],
        [3, 1, 2],
        [2, 1, 3],
        [1, 2, 3, 4],
        [4, 3, 2, 1],
        [2, 2, 1, 2],
        [1, 1, 2, 2, 3, 3],
        [5, 4, 3, 2, 1],
        [1, 3, 2, 4],
        [2, 4, 1, 3],
        [10, 9, 8, 7, 6, 5],
        [-5, -1, -3, -2],
        [0, 0, -1, 0],
        [100, 100, 100, 100],
        [1, 2, 1, 2, 1],
        [3, 3, 1, 1, 2],
        [9, 8, 7, 6, 5, 4, 3, 2, 1],
        [1, 2, 3, 2, 1],
        [7, 1, 7, 1, 7],
        [0, -1, -2, -3],
        [2, 1, 1, 2, 1],
        [5, 1, 5, 1, 5],
        [1, 1, 1, 2, 2, 1],
        [4, 2, 4, 2, 4],
        [8, 7, 6, 5, 4, 3, 2, 1, 0],
        [1, 3, 3, 2, 2, 1],
        [6, 5, 4, 3, 2, 1, 0, -1],
        [2, 2, 2, 1, 1, 1],
    ]
    for _ in range(8):
        length = rng.randint(0, 6)
        cases.append([rng.randint(-3, 4) for _ in range(length)])
    return [(case,) for case in cases]


def gen_large(rng):
    size = 2000
    cases = [
        [rng.randint(-10 ** 9, 10 ** 9) for _ in range(size)],
        [rng.randint(-5, 5) for _ in range(size)],
        list(range(size)),
    ]
    return [(case,) for case in cases]
