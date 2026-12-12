SPEC = '''
lowbit_dominance_xor_cutoff_batch(points, queries)

For a nonnegative integer n, define lowbit(n) = n & -n for n > 0 and lowbit(0) = 0.
For a point p = (x, y), let z(p) = x XOR y and L(p) = lowbit(z(p)).

For a query (X, Y, C), count points p = (x, y) such that:
  x <= X,
  y <= Y,
  L(p) <= C.

Return a list of integers, one per query, in the same order.

Input limits:
  0 <= len(points) <= 20000
  0 <= len(queries) <= 20000
  0 <= x, y, X, Y <= 1000000000
  0 <= C <= 2147483648
All values are Python integers.

The solution must handle the largest sizes in about one second.

Worked example:
  points = [(1, 2), (2, 3), (4, 4), (8, 4)]
  queries = [(4, 4, 1), (8, 4, 4), (8, 4, 2)]
  lowbit values are: (1,2)->1, (2,3)->1, (4,4)->0, (8,4)->4
  returns [3, 4, 3]
'''

ENTRY = "lowbit_dominance_xor_cutoff_batch"

def brute(points, queries):
    def lowbit(n):
        if n == 0:
            return 0
        return n & -n

    answers = []
    for X, Y, C in queries:
        count = 0
        for x, y in points:
            z = x ^ y
            if x <= X and y <= Y and lowbit(z) <= C:
                count += 1
        answers.append(count)
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([], [(5, 5, 8)]),
        ([(0, 0)], [(0, 0, 0)]),
        ([(0, 0)], [(0, 0, 1)]),
        ([(1, 1)], [(1, 1, 0)]),
        ([(1, 2)], [(1, 2, 1)]),
        ([(1, 2)], [(1, 2, 0)]),
        ([(2, 2)], [(2, 2, 2)]),
        ([(2, 3)], [(2, 3, 1)]),
        ([(2, 3)], [(2, 3, 0)]),
        ([(4, 1)], [(4, 1, 2)]),
        ([(4, 1)], [(4, 1, 1)]),
        ([(4, 1)], [(4, 1, 0)]),
        ([(4, 4)], [(4, 4, 4)]),
        ([(8, 4)], [(8, 4, 4)]),
        ([(8, 4)], [(8, 4, 2)]),
        ([(8, 4)], [(8, 4, 8)]),
        ([(6, 3)], [(6, 3, 2)]),
        ([(6, 3)], [(6, 3, 1)]),
        ([(6, 3)], [(6, 3, 0)]),
        ([(12, 8)], [(12, 8, 4)]),
        ([(12, 8)], [(12, 8, 2)]),
        ([(12, 8)], [(12, 8, 8)]),
        ([(5, 10)], [(5, 10, 1)]),
        ([(5, 10)], [(5, 10, 0)]),
        ([(7, 9)], [(7, 9, 2)]),
        ([(7, 9)], [(7, 9, 1)]),
        ([(7, 9)], [(7, 9, 4)]),
        ([(3, 5), (6, 7), (3, 7)], [(6, 7, 1)]),
        ([(1, 1), (2, 2), (3, 3)], [(3, 3, 0)]),
    ]
    for _ in range(10):
        n = rng.randint(0, 5)
        q = rng.randint(0, 5)
        pts = [(rng.randint(0, 7), rng.randint(0, 7)) for _ in range(n)]
        qs = [(rng.randint(0, 7), rng.randint(0, 7), rng.randint(0, 8)) for _ in range(q)]
        cases.append((pts, qs))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        q = 20000
        pts = [(rng.randint(0, 1000000000), rng.randint(0, 1000000000)) for _ in range(n)]
        qs = [(rng.randint(0, 1000000000), rng.randint(0, 1000000000), rng.randint(0, 2147483648)) for _ in range(q)]
        cases.append((pts, qs))
    return cases
