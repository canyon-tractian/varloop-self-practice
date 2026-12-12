SPEC = '''
xor_cut_line_feasibility(a, cut_weights, target)

You are given a list a of nonnegative integers, a list cut_weights of length len(a) - 1, and a nonnegative integer target.

We may cut some adjacent boundaries between a[i-1] and a[i] for i = 1, ..., len(a) - 1. Cutting boundary i costs cut_weights[i - 1]. After the cuts, a is split into consecutive blocks. Every resulting block must have XOR equal to target.

Return the minimum total cut cost over all valid choices of cuts, or -1 if no such partition exists.

Limits: len(a) <= 2500; every element of a, every cut_weights entry, and target are nonnegative integers with a[i], target < 2^20 and cut_weights[i] <= 10^6. The solution must handle the largest sizes in about a second.

Worked example:
a = [1, 2, 3]
cut_weights = [5, 7]
target = 1

The valid partition is [1] and [2, 3]: 1 has XOR 1, and 2 ^ 3 = 1. The only cut is boundary i = 2, whose cost is cut_weights[1] = 7. Return 7.
'''

ENTRY = "xor_cut_line_feasibility"


def brute(a, cut_weights, target):
    n = len(a)
    best = None

    def rec(start, cost):
        nonlocal best
        if start == n:
            if best is None or cost < best:
                best = cost
            return
        x = 0
        for j in range(start, n):
            x ^= a[j]
            if x == target:
                add = cut_weights[start - 1] if start > 0 else 0
                rec(j + 1, cost + add)

    rec(0, 0)
    return -1 if best is None else best


def gen_small(rng):
    cases = [
        ([], [], 0),
        ([], [], 9),
        ([7], [], 7),
        ([7], [], 8),
        ([1, 2, 3], [5, 7], 1),
        ([1, 1], [4], 0),
        ([1, 1], [4], 1),
        ([2, 3], [9], 1),
        ([2, 3, 1], [5, 6], 1),
        ([5, 5, 5], [3, 4], 5),
        ([5, 5, 5], [3, 4], 0),
        ([0, 0, 0], [1, 2], 0),
        ([0, 1, 1], [8, 2], 0),
        ([3, 1, 2], [6, 1], 0),
        ([1, 2, 3, 4], [2, 3, 4], 7),
        ([1, 2, 3, 4], [2, 3, 4], 0),
        ([15, 15, 15, 15], [9, 9, 9], 15),
        ([15, 15, 15, 15], [9, 9, 9], 0),
        ([8, 4, 12], [7, 7], 4),
        ([8, 4, 12], [7, 7], 12),
        ([1, 2, 3, 4, 5], [1, 2, 3, 4], 1),
        ([1, 2, 3, 4, 5], [1, 2, 3, 4], 5),
        ([9, 9, 9, 9, 9], [1, 1, 1, 1], 9),
        ([9, 9, 9, 9, 9], [1, 1, 1, 1], 0),
        ([6, 3, 5], [2, 2], 6),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 7)
        a = [rng.randint(0, 15) for _ in range(n)]
        cw = [rng.randint(0, 20) for _ in range(max(0, n - 1))]
        t = rng.randint(0, 15)
        cases.append((a, cw, t))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2500
        a = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        cw = [rng.randint(0, 10 ** 6) for _ in range(n - 1)]
        t = rng.randint(0, (1 << 20) - 1)
        cases.append((a, cw, t))
    return cases
