SPEC = '''
minimum_cost_xor_difference_cover(points, constraints)

Given n points `points[0..n-1]`, each point is a bit (0 or 1). `constraints` has length n-1 and contains bits `d_0..d_{n-2}`.

We must partition the sequence into nonempty contiguous intervals. The xor of an interval is the xor of its points. The cost of an interval is 1 if its xor is 0 and 2 otherwise. For every i in 0..n-2, let A be the interval containing i and B the interval containing i+1. The xor of xor(A) and xor(B) must equal constraints[i].

Return the minimum total cost of such a partition, or -1 if no partition satisfies all constraints.

Input limits: 0 <= n <= 2000; points and constraints are bits; constraints has length n-1. A solution must handle the largest inputs in about one second.

Worked example: points = [1, 0], constraints = [1]. The only feasible partition is [1], [0], with interval xors 1 and 0, costs 2 and 1, total 3; the single interval has xor 1 and would make the required xor 0 for d_0=1. Return 3.
'''

ENTRY = "minimum_cost_xor_difference_cover"

def brute(points, constraints):
    n = len(points)
    best = None

    def rec(start, boundaries, xors, total):
        nonlocal best
        if start == n:
            seg_of = [0] * n
            for idx, (l, r) in enumerate(boundaries):
                for k in range(l, r + 1):
                    seg_of[k] = idx
            ok = True
            for i, d in enumerate(constraints):
                a = xors[seg_of[i]]
                b = xors[seg_of[i + 1]]
                if (a ^ b) != d:
                    ok = False
                    break
            if ok:
                if best is None or total < best:
                    best = total
            return
        for end in range(start, n):
            xor = 0
            for k in range(start, end + 1):
                xor ^= points[k]
            cost = 1 if xor == 0 else 2
            rec(end + 1, boundaries + [(start, end)], xors + [xor], total + cost)

    rec(0, [], [], 0)
    return -1 if best is None else best

def gen_small(rng):
    tuples = [
        ([], []),
        ([0], []),
        ([1], []),
        ([0, 0], [0]),
        ([1, 1], [0]),
        ([1, 0], [1]),
        ([1, 0], [0]),
        ([1, 1], [1]),
        ([0, 1, 0], [0, 0]),
        ([1, 0, 1], [0, 0]),
        ([1, 0, 1], [1, 0]),
        ([1, 1, 0], [0, 1]),
    ]
    while len(tuples) < 25:
        n = rng.randint(0, 5)
        points = [rng.randint(0, 1) for _ in range(n)]
        constraints = [rng.randint(0, 1) for _ in range(n - 1)]
        tuples.append((points, constraints))
    return tuples

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 2000
        points = [rng.randint(0, 1) for _ in range(n)]
        constraints = [rng.randint(0, 1) for _ in range(n - 1)]
        out.append((points, constraints))
    return out
