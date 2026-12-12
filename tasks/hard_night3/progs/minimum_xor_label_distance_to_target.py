SPEC = '''minimum_xor_label_distance_to_target(weights, target, constraints)

Assign each item i in 0..n-1 a binary label x_i in {0, 1}. The weighted distance of item i from target bit target[i] is weights[i] * (x_i xor target[i]). A constraint is a tuple (indices, parity) meaning XOR of x_i over i in indices equals parity. The constraints are always satisfiable, are linearly independent over GF(2), and their rank is at least n - 14.

Return the minimum possible sum over all items of weights[i] * (x_i xor target[i]).

Input limits: n is at most 1000; weights are positive integers up to 1000000; target is a list of 0/1 of length n; constraints is a list of tuples (indices, parity), where indices is a nonempty list of distinct item indices and parity is 0 or 1. The solution must handle the largest sizes in about one second.

Worked example:
weights = [1, 2, 4]
target = [1, 0, 1]
constraints = [([0, 1], 0)]
The constraint forces x_0 = x_1. Choosing labels [0, 0, 1] gives distance 1*(0 xor 1) + 2*(0 xor 0) + 4*(1 xor 1) = 1, which is minimal. Return 1.
'''

ENTRY = "minimum_xor_label_distance_to_target"


def brute(weights, target, constraints):
    n = len(weights)
    best = None
    for mask in range(1 << n):
        x = [(mask >> i) & 1 for i in range(n)]
        ok = True
        for indices, parity in constraints:
            p = 0
            for i in indices:
                p ^= x[i]
            if p != parity:
                ok = False
                break
        if not ok:
            continue
        dist = 0
        for i in range(n):
            dist += weights[i] * (x[i] ^ target[i])
        if best is None or dist < best:
            best = dist
    return -1 if best is None else best


def gen_small(rng):
    cases = [
        ([], [], []),
        ([7], [0], []),
        ([7], [1], []),
        ([7], [0], [([0], 1)]),
        ([7], [1], [([0], 0)]),
        ([1, 1], [0, 0], [([0, 1], 1)]),
        ([10, 1], [0, 0], [([0, 1], 1)]),
        ([3, 3], [0, 0], [([0, 1], 1)]),
        ([1, 2, 3], [1, 0, 1], [([0, 1, 2], 0)]),
        ([5, 5], [0, 0], [([0, 1], 0)]),
        ([1, 100], [1, 0], [([0, 1], 1)]),
        ([2, 2, 2, 2], [1, 1, 1, 1], [([0, 1, 2, 3], 0)]),
    ]
    while len(cases) < 28:
        n = rng.randint(0, 8)
        weights = [rng.randint(1, 4) for _ in range(n)]
        target = [rng.randint(0, 1) for _ in range(n)]
        x = [rng.randint(0, 1) for _ in range(n)]
        constraints = []
        for _ in range(rng.randint(0, 3)):
            size = rng.randint(1, n) if n else 0
            if size == 0:
                continue
            indices = sorted(rng.sample(range(n), size))
            parity = 0
            for i in indices:
                parity ^= x[i]
            constraints.append((indices, parity))
        cases.append((weights, target, constraints))
    return cases


def gen_large(rng):
    cases = []
    n = 1000
    d = 14
    for _ in range(3):
        weights = [rng.randint(1, 100) for _ in range(n)]
        target = [rng.randint(0, 1) for _ in range(n)]
        constraints = []
        for i in range(n - d):
            a = [rng.randint(0, 1) for _ in range(d)]
            b = rng.randint(0, 1)
            indices = [i] + [n - d + j for j in range(d) if a[j]]
            constraints.append((indices, b))
        cases.append((weights, target, constraints))
    return cases
