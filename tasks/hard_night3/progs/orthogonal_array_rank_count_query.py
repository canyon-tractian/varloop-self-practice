import itertools

SPEC = '''
orthogonal_array_rank_count_query(k, m, threshold, constraints)

You are given k columns and a modulus m, where m is one of 2, 3, or 5. Each row is an assignment x_1, ..., x_k in Z_m. A constraint is a pair (coeffs, rhs) meaning sum_i coeffs[i] * x_i ≡ rhs (mod m). The pattern rank of a row is the number of distinct values appearing in it. Return the number of assignments satisfying every constraint whose pattern rank is strictly less than threshold.

Limits: 1 <= k <= 22, m in {2, 3, 5}, 0 <= threshold <= m + 1, 0 <= len(constraints) <= 40, each coeffs has length k with entries in 0..m-1, and each rhs is in 0..m-1. Brute force is exponential; a correct solution must handle k = 22, m = 3 or 5 in about a second.

Worked example: orthogonal_array_rank_count_query(2, 2, 3, [([1, 1], 1)]) returns 2. The assignments satisfying x_1 + x_2 ≡ 1 (mod 2) are (0, 1) and (1, 0); each has pattern rank 2, and 2 < 3, so both are counted.
'''

ENTRY = "orthogonal_array_rank_count_query"


def brute(k, m, threshold, constraints):
    count = 0
    for row in itertools.product(range(m), repeat=k):
        ok = True
        for coeffs, rhs in constraints:
            s = 0
            for c, x in zip(coeffs, row):
                s += c * x
            if s % m != rhs % m:
                ok = False
                break
        if ok and len(set(row)) < threshold:
            count += 1
    return count


def gen_small(rng):
    tuples = [
        (1, 2, 1, []),
        (1, 2, 2, []),
        (2, 2, 1, []),
        (2, 2, 0, []),
        (2, 2, 3, []),
        (2, 2, 2, [([1, 1], 1)]),
        (2, 2, 3, [([1, 1], 1)]),
        (2, 2, 2, [([1, 0], 0), ([1, 0], 1)]),
        (3, 3, 2, [([1, 1, 1], 0)]),
        (3, 3, 4, []),
        (4, 3, 2, [([1, 1, 0, 0], 0), ([0, 0, 1, 1], 1)]),
        (2, 3, 2, [([1, 1], 0)]),
        (2, 3, 3, [([1, 1], 0)]),
        (1, 5, 1, []),
        (1, 5, 2, []),
        (3, 2, 2, [([1, 1, 1], 1)]),
        (3, 2, 3, [([1, 1, 1], 1)]),
        (4, 2, 2, [([1, 1, 1, 1], 0)]),
        (2, 5, 2, [([1, 2], 3)]),
        (3, 5, 3, [([1, 1, 1], 0)]),
        (5, 2, 2, []),
        (5, 2, 3, []),
        (4, 3, 3, [([1, 1, 1, 1], 0)]),
        (3, 3, 2, [([1, 2, 1], 1)]),
        (2, 2, 2, [([1, 1], 0)]),
        (2, 2, 2, [([1, 1], 1), ([1, 0], 0)]),
        (3, 2, 2, [([1, 1, 0], 0), ([0, 1, 1], 1)]),
    ]
    for _ in range(12):
        k = rng.randint(1, 4)
        m = rng.choice([2, 3])
        threshold = rng.randint(0, m + 1)
        nc = rng.randint(0, 3)
        constraints = []
        for _ in range(nc):
            coeffs = [rng.randint(0, m - 1) for _ in range(k)]
            rhs = rng.randint(0, m - 1)
            constraints.append((coeffs, rhs))
        tuples.append((k, m, threshold, constraints))
    return tuples


def gen_large(rng):
    def rand_constraints(k, m, nc):
        constraints = []
        for _ in range(nc):
            coeffs = [rng.randint(0, m - 1) for _ in range(k)]
            rhs = rng.randint(0, m - 1)
            constraints.append((coeffs, rhs))
        return constraints

    return [
        (22, 3, 2, rand_constraints(22, 3, 8)),
        (22, 5, 3, rand_constraints(22, 5, 12)),
        (22, 2, 2, rand_constraints(22, 2, 40)),
    ]
