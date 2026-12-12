SPEC = '''
sparse_convolution_root_count_batch(polynomials, derivative_orders, limit)

polynomials: list of sparse integer polynomials. Each polynomial is a dict mapping a nonnegative integer exponent e to a nonzero integer coefficient a. The polynomial is sum_e a * x**e.
derivative_orders: list of nonnegative integers d.
limit: nonnegative integer B.

Return a list of lists: for each polynomial in order, a list with one integer for each derivative order in order. The integer is the number of distinct integers x with -B <= x <= B such that the d-th derivative of the polynomial has x as a root.

Rules:
- The d-th derivative is computed by repeated formal differentiation.
- If the d-th derivative is the zero polynomial, every integer in [-B, B] is a root, so the count is 2*B + 1.
- Empty polynomials are zero polynomials.
- Count distinct integer roots, not algebraic roots.
- Return plain Python literals only.

Limits:
- len(polynomials) <= 80
- exponents 0..120
- coefficients abs(a) <= 1000
- derivative orders 0..6
- limit 0..5000
- The solution must handle the largest sizes in about a second.

Worked example:
polynomials = [{0: 2, 1: -3, 2: 1}]
derivative_orders = [0, 1]
limit = 3
Returns [[2, 0]]
because x^2 - 3x + 2 has integer roots 1 and 2, while its first derivative 2x - 3 has no integer root.
'''

ENTRY = "sparse_convolution_root_count_batch"


def brute(polynomials, derivative_orders, limit):
    results = []
    for p in polynomials:
        row = []
        for d in derivative_orders:
            q = derivative(p, d)
            row.append(count_integer_roots_brute(q, limit))
        results.append(row)
    return results


def derivative(p, d):
    q = {}
    for e, a in p.items():
        if e >= d:
            falling = math.factorial(e) // math.factorial(e - d)
            q[e - d] = q.get(e - d, 0) + a * falling
    return {e: a for e, a in q.items() if a != 0}


def eval_poly(q, x):
    total = 0
    for e, a in q.items():
        total += a * (x ** e)
    return total


def count_integer_roots_brute(q, limit):
    if not q:
        return 2 * limit + 1
    count = 0
    for x in range(-limit, limit + 1):
        if eval_poly(q, x) == 0:
            count += 1
    return count


def gen_small(rng):
    cases = [
        ([], [0], 2),
        ([{}], [0], 2),
        ([{2: 3}], [0, 2, 3], 3),
        ([{0: 2, 1: -3, 2: 1}], [0, 1], 3),
        ([{0: 4, 1: -4, 2: 1}], [0], 3),
        ([{3: 1}], [0, 1, 2, 3, 4], 2),
        ([{0: 1, 1: 1}], [0], 2),
        ([{1: -3, 2: 1}], [0], 4),
        ([{0: 6, 1: -5, 2: 1}], [0, 1], 4),
        ([{0: -6, 1: 11, 2: -6, 3: 1}], [0, 1], 4),
        ([{0: 1, 1: -1, 2: 1}], [0], 1),
        ([{0: -2, 1: 1, 2: 1}], [0], 2),
        ([{0: 0, 1: 1}] if False else [{1: 1}], [0], 0),
        ([{0: 5, 1: -1}], [0], 0),
        ([{0: 1, 1: -2, 2: 1}], [0, 1, 2], 2),
        ([{0: -1, 1: 2, 2: -1}], [0, 1], 2),
        ([{0: 0, 1: 2}] if False else [{1: 2}], [0, 1], 3),
        ([{0: 1, 1: 1, 2: 1}], [0], 5),
        ([{0: -6, 1: 0, 2: 5, 3: -1}] if False else [{0: -6, 1: 5, 2: -1}], [0, 1], 4),
        ([{0: 1, 1: -1, 2: 1, 3: -1}], [0, 2], 2),
        ([{0: 2, 1: -1, 2: 1}], [0], 10),
        ([{0: -1, 1: 1, 2: -1}], [0], 10),
        ([{0: 1, 1: -3, 2: 2}], [0, 1], 3),
        ([{0: 6, 1: -7, 2: 2}], [0, 1], 4),
        ([{0: -1, 1: 0, 2: 1}] if False else [{0: -1, 2: 1}], [0], 2),
    ]
    for _ in range(12):
        degree = rng.randint(0, 3)
        p = {}
        for e in range(degree + 1):
            a = rng.randint(-2, 2)
            if a != 0:
                p[e] = a
        if not p:
            p = {0: 1}
        orders = [rng.randint(0, 4) for _ in range(rng.randint(1, 3))]
        cases.append(([p], orders, rng.randint(0, 3)))
    return cases


def gen_large(rng):
    def make_poly():
        p = {}
        for e in range(121):
            a = rng.randint(-1000, 1000)
            if a == 0:
                a = 1
            p[e] = a
        return p

    return [
        ([make_poly() for _ in range(80)], [0, 1, 2, 3, 4, 5, 6], 5000),
        ([make_poly() for _ in range(80)], [0, 1, 2, 3, 4, 5, 6], 5000),
        ([make_poly() for _ in range(80)], [0, 1, 2, 3, 4, 5, 6], 5000),
    ]
