import random

SPEC = '''
maximum_plateau_after_circular_swaps_with_budget(a, b)

You are given a circular list a of n integers and an integer budget b. A swap chooses two distinct indices i and j in [0, n - 1] and exchanges their values. At most b swaps may be performed.

After the swaps, a consistently sorted circular plateau is a nonempty cyclic interval of consecutive positions, wrapping around the end of the list, whose values are all equal. The length of a plateau is the number of positions in that interval.

Return the maximum possible length of a circular plateau after at most b swaps. If n == 0, return 0. If n == 1, return 1.

Input limits: 0 <= n <= 5000; 0 <= b <= 100; each value is an integer in [-1000000000, 1000000000]. The solution must handle the largest cases in about one second.

Example: maximum_plateau_after_circular_swaps_with_budget([1, 2, 1, 2], 1) returns 2.
'''

ENTRY = "maximum_plateau_after_circular_swaps_with_budget"

def brute(a, b):
    n = len(a)
    if n == 0:
        return 0

    seen = {tuple(a)}
    current = {tuple(a)}
    for _ in range(b):
        nxt = set()
        for arr in current:
            for i in range(n):
                for j in range(i + 1, n):
                    lst = list(arr)
                    lst[i], lst[j] = lst[j], lst[i]
                    t = tuple(lst)
                    if t not in seen:
                        seen.add(t)
                        nxt.add(t)
        current = nxt
        if not current:
            break

    best = 0
    for arr in seen:
        local_best = 1
        for s in range(n):
            value = arr[s]
            count = 1
            for k in range(1, n):
                if arr[(s + k) % n] == value:
                    count += 1
                else:
                    break
            if count > local_best:
                local_best = count
        if local_best > best:
            best = local_best
    return best

def gen_small(rng):
    cases = [
        ([], 0),
        ([], 7),
        ([5], 0),
        ([5], 4),
        ([1, 1], 0),
        ([1, 2], 0),
        ([1, 2], 1),
        ([1, 2, 1], 1),
        ([1, 2, 3], 2),
        ([7, 7, 7, 7], 0),
        ([9, 9, 9, 9], 2),
        ([1, 2, 1, 2], 1),
        ([2, 2, 1, 1], 1),
        ([5, 1, 5, 1], 2),
        ([3, 3, 2, 2, 3], 1),
        ([4, 4, 4, 1, 1], 1),
        ([1, 2, 3, 4], 2),
        ([5, 5, 5, 5, 5], 0),
        ([1, 1, 2, 2, 3, 3], 2),
        ([8, 8, 8, 8, 8, 8], 2),
        ([1, 2, 3, 4, 5, 6], 2),
        ([10, 10, 20, 20, 30, 30], 2),
        ([1, 1, 1, 2, 2, 2], 1),
        ([2, 1, 2, 1, 2, 1], 2),
        ([1000000000, 1000000000, -1000000000, 1000000000], 1),
        ([-1000000000, -1000000000, -1000000000, 5], 2),
        ([0, 1, 0, 1, 0, 1], 2),
        ([6, 6, 6, 6, 6, 6], 1),
        ([1, 2, 3, 4, 5, 6], 1),
        ([2, 2, 2, 2, 2, 2], 2),
        ([1, 1, 2, 2, 2, 2], 1),
        ([3, 3, 3, 3, 3, 3, 3], 2),
        ([1, 2, 1, 2, 1, 2], 2),
        ([4, 4, 4, 4, 4, 4, 4, 4], 2),
        ([1, 1, 1, 1, 1, 1, 1, 1], 2),
        ([2, 1, 2, 1, 2, 1, 2, 1], 2),
    ]
    for _ in range(10):
        n = rng.randint(0, 5)
        b = rng.randint(0, 2)
        a = [rng.randint(0, 2) for _ in range(n)]
        cases.append((a, b))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 5000
        b = rng.randint(20, 60)
        a = [rng.randint(0, 9) for _ in range(n)]
        cases.append((a, b))
    return cases
