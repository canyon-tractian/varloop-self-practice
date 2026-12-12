import random

SPEC = '''
Task: subset_bitmask_partition_min_imbalance_count(items, delta)

items is a list of distinct nonnegative integers, each representing a bitmask over bits 0..17.
Each bitmask has popcount at most 5. delta is a nonnegative integer.

A partition assigns every item to one of two unlabeled groups; an empty group is allowed.
The same partition is counted once, even if the two groups are swapped.
The sum of a group is the sum of the integer values of the bitmasks in that group.
A partition is valid exactly when abs(sum(group1) - sum(group2)) <= delta.
Return the number of valid partitions as a Python int.

Input limits: len(items) <= 26, delta <= 1000. The solution must handle the largest sizes in about a second.

Worked example:
subset_bitmask_partition_min_imbalance_count([1, 2, 3], 2) == 2
The valid partitions are {2} | {1, 3} with sums 2 and 4 (difference 2), and {3} | {1, 2} with sums 3 and 3 (difference 0).
'''

ENTRY = "subset_bitmask_partition_min_imbalance_count"

def brute(items, delta):
    n = len(items)
    if n == 0:
        return 1
    full = (1 << n) - 1
    total = sum(items)
    count = 0
    for mask in range(1 << n):
        comp = full ^ mask
        if mask > comp:
            continue
        s = 0
        for i, item in enumerate(items):
            if (mask >> i) & 1:
                s += item
        if abs(s - (total - s)) <= delta:
            count += 1
    return count

def gen_small(rng):
    cases = [
        ([], 0),
        ([], 9),
        ([0], 0),
        ([0], 4),
        ([2], 2),
        ([2], 1),
        ([3, 7], 4),
        ([3, 7], 3),
        ([1, 2, 3], 2),
        ([1, 2, 3], 0),
        ([1, 2, 3], 100),
        ([7, 8], 1),
        ([7, 8], 0),
        ([9, 10, 11], 2),
        ([4, 5, 6, 7], 3),
        ([1, 4, 8, 16], 0),
        ([2, 4, 8, 16], 0),
        ([15, 16], 1),
        ([31, 32], 1),
        ([31, 32], 0),
        ([3, 5, 8], 2),
        ([2, 3, 5, 7], 1),
        ([1, 2, 4, 8, 16], 0),
    ]
    valid_masks = [m for m in range(16) if bin(m).count('1') <= 3]
    for _ in range(12):
        m = rng.randint(0, 5)
        items = rng.sample(valid_masks, m)
        delta = rng.randint(0, 8)
        cases.append((items, delta))
    return cases

def gen_large(rng):
    n = 18
    masks = []
    for mask in range(1, 1 << n):
        pc = bin(mask).count('1')
        if 2 <= pc <= 5:
            masks.append(mask)
    cases = []
    for delta in (300, 700, 1000):
        items = rng.sample(masks, 26)
        cases.append((items, delta))
    return cases
