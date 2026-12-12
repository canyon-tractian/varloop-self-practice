SPEC = '''subset_xor_plus_order_preference_count(a, keys, budget)

Given a list `a` of n nonnegative integers, a list `keys` of n distinct integers that gives a total order on the elements, and a nonnegative integer `budget`, count the subsets S of indices {0, ..., n-1} such that:
1. If i < j are both in S, then keys[i] < keys[j].
2. The bitwise XOR of a[i] for i in S is <= budget.

The empty subset is counted when its XOR, which is 0, satisfies the budget. Return the number of such subsets as an integer.

Input limits: 0 <= n <= 150, 0 <= a[i] < 1024, keys is a permutation of 0..n-1, and 0 <= budget < 1024. The solution must handle n = 150 in about a second.

Worked example: a = [1, 2, 3], keys = [0, 1, 2], budget = 1. The valid subsets are {}, {0}, {1, 2}, and {0, 1, 2}, so the function returns 4.'''

ENTRY = "subset_xor_plus_order_preference_count"

def brute(a, keys, budget):
    n = len(a)
    count = 0
    for mask in range(1 << n):
        indices = [i for i in range(n) if ((mask >> i) & 1)]
        xor_value = 0
        previous_key = None
        ok = True
        for i in indices:
            xor_value ^= a[i]
            if previous_key is not None and not (previous_key < keys[i]):
                ok = False
                break
            previous_key = keys[i]
        if ok and xor_value <= budget:
            count += 1
    return count

def gen_small(rng):
    tuples = [
        ([], [], 0),
        ([0], [0], 0),
        ([1023], [0], 1023),
        ([5], [0], 4),
        ([5], [0], 5),
        ([1, 2], [0, 1], 3),
        ([1, 2], [1, 0], 3),
        ([1, 2], [0, 1], 0),
        ([0, 0, 0], [0, 1, 2], 0),
        ([7, 7, 7], [2, 1, 0], 7),
        ([0, 1, 2, 3, 4, 5, 6, 7], list(range(8)), 15),
        ([0, 1, 2, 3, 4, 5, 6, 7], list(range(7, -1, -1)), 15),
        ([1023] * 6, list(range(6)), 1023),
        ([1023] * 6, list(range(5, -1, -1)), 0),
        ([3, 3, 3, 3], [0, 1, 2, 3], 3),
        ([3, 3, 3, 3], [3, 2, 1, 0], 3),
        ([9, 8, 7, 6, 5], [4, 3, 2, 1, 0], 10),
        ([9, 8, 7, 6, 5], [0, 1, 2, 3, 4], 10),
        ([1, 2, 4, 8, 16], [0, 1, 2, 3, 4], 31),
        ([1, 2, 4, 8, 16], [4, 3, 2, 1, 0], 31),
        ([2, 4, 8, 16, 32], [0, 1, 2, 3, 4], 63),
        ([2, 4, 8, 16, 32], [4, 3, 2, 1, 0], 63),
        ([5, 10, 15, 20, 25, 30], [0, 1, 2, 3, 4, 5], 31),
        ([5, 10, 15, 20, 25, 30], [5, 4, 3, 2, 1, 0], 31),
        ([1, 3, 5, 7, 9, 11, 13, 15], list(range(8)), 15),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 7)
        a = [rng.randint(0, 15) for _ in range(n)]
        keys = list(range(n))
        rng.shuffle(keys)
        budget = rng.randint(0, 15)
        tuples.append((a, keys, budget))
    return tuples

def gen_large(rng):
    result = []
    for _ in range(3):
        n = 150
        a = [rng.randint(0, 1023) for _ in range(n)]
        keys = list(range(n))
        rng.shuffle(keys)
        budget = rng.randint(0, 1023)
        result.append((a, keys, budget))
    return result
