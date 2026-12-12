import itertools

SPEC = '''
prefix_suffix_balancing_array_min_cost_relabel

Signature:
    prefix_suffix_balancing_array_min_cost_relabel(a, k)

Input:
    a: a list of n integers, each in {1, ..., k}.
    k: an integer with 1 <= k <= 4.

Rules:
    You may relabel elements of a by changing any element to any value in {1, ..., k}.
    Relabeling one element costs 1.
    For every prefix of length i = 1, ..., n, let c_v be the number of elements equal to v in that prefix.
    The prefix is frequency-balanced iff max_v(c_v) - min_v(c_v) <= 1.
    Return the minimum total cost of relabelings that makes every prefix frequency-balanced.

Input size limits:
    0 <= n <= 2000
    1 <= k <= 4
    The solution must handle the largest sizes in about a second.

Worked example:
    a = [1, 1, 1], k = 2
    Relabel the second element from 1 to 2, giving [1, 2, 1].
    Prefix counts are:
        length 1: (1, 0), difference 1
        length 2: (1, 1), difference 0
        length 3: (2, 1), difference 1
    The cost is 1, and cost 0 is impossible because the first two elements are both 1.
    Return 1.
'''

ENTRY = "prefix_suffix_balancing_array_min_cost_relabel"


def brute(a, k):
    n = len(a)
    best = None
    for vals in itertools.product(range(1, k + 1), repeat=n):
        counts = [0] * (k + 1)
        cost = 0
        ok = True
        for i, v in enumerate(vals, start=1):
            counts[v] += 1
            if v != a[i - 1]:
                cost += 1
            local = counts[1:]
            if max(local) - min(local) > 1:
                ok = False
                break
        if ok:
            if best is None or cost < best:
                best = cost
    return best


def gen_small(rng):
    cases = [
        ([], 1),
        ([], 2),
        ([1], 1),
        ([1], 2),
        ([2], 3),
        ([1, 2], 2),
        ([1, 1], 2),
        ([1, 2, 1], 2),
        ([1, 1, 2], 2),
        ([2, 2, 2], 3),
        ([1, 2, 3], 3),
        ([1, 1, 2, 2], 2),
        ([1, 2, 1, 2], 2),
        ([1, 2, 3, 1], 3),
        ([1, 2, 3, 4], 4),
        ([1, 1, 1, 1], 2),
        ([1, 2, 1, 2, 1], 2),
        ([1, 2, 3, 1, 2], 3),
        ([1, 2, 3, 4, 1], 4),
        ([1, 2, 3, 4, 3], 4),
        ([2, 1, 2, 1, 2], 2),
        ([3, 2, 1, 3, 2], 3),
        ([4, 3, 2, 1, 4], 4),
        ([1, 2, 3, 4, 3, 2], 4),
        ([1, 2, 3, 4, 3, 2, 1], 4),
    ]
    for _ in range(10):
        n = rng.randint(0, 5)
        k = rng.randint(1, 3)
        a = [rng.randint(1, k) for _ in range(n)]
        cases.append((a, k))
    return cases


def gen_large(rng):
    n = 2000
    return [
        ([1] * n, 4),
        ([(i % 4) + 1 for i in range(n)], 4),
        ([rng.randint(1, 4) for _ in range(n)], 4),
    ]
