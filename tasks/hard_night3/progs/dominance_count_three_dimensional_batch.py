SPEC = '''
dominance_count_three_dimensional_batch(points_a, points_b, points_c, window)

You are given three arrays of points in 3D:
  points_a: list of 3-tuples (x, y, z) of integers
  points_b: list of 3-tuples (x, y, z) of integers
  points_c: list of 3-tuples (x, y, z) of integers
and a nonnegative integer window.

A triple is an ordered choice (a, b, c), where a is one element of points_a,
b is one element of points_b, and c is one element of points_c. Duplicate
points are counted separately by their indices.

The triple is valid iff all of the following hold:
  1. a dominates b: a[i] >= b[i] for i in {0, 1, 2};
  2. b dominates c: b[i] >= c[i] for i in {0, 1, 2};
  3. c is within the query window of a: a[i] - c[i] <= window for i in {0, 1, 2}.

Return the number of valid triples as a Python integer.

Input size limits:
  len(points_a), len(points_b), len(points_c) <= 1000
  coordinates are integers in [-10^9, 10^9]
  0 <= window <= 10^9

The solution must handle the largest sizes in about one second.

Worked example:
  points_a = [(5, 5, 5)]
  points_b = [(4, 5, 5)]
  points_c = [(3, 5, 5)]
  window = 2
  returns 1, because a >= b, b >= c, and a - c = (2, 0, 0) <= 2 componentwise.
'''

ENTRY = "dominance_count_three_dimensional_batch"

def brute(points_a, points_b, points_c, window):
    count = 0
    for a in points_a:
        for b in points_b:
            if not all(a[i] >= b[i] for i in range(3)):
                continue
            for c in points_c:
                if all(b[i] >= c[i] for i in range(3)) and all(a[i] - c[i] <= window for i in range(3)):
                    count += 1
    return count

def gen_small(rng):
    cases = [
        ([], [], [], 0),
        ([], [(1, 1, 1)], [(1, 1, 1)], 5),
        ([(1, 2, 3)], [], [(1, 2, 3)], 5),
        ([(1, 2, 3)], [(1, 2, 3)], [], 5),
        ([(1, 2, 3)], [(1, 2, 3)], [(1, 2, 3)], 0),
        ([(5, 5, 5)], [(4, 5, 5)], [(3, 5, 5)], 2),
        ([(5, 5, 5)], [(4, 5, 5)], [(3, 5, 5)], 1),
        ([(2, 2, 2), (2, 2, 2)], [(2, 2, 2)], [(2, 2, 2)], 0),
        ([(10 ** 9, -10 ** 9, 0)], [(10 ** 9, -10 ** 9, 0)], [(10 ** 9, -10 ** 9, 0)], 0),
        ([(-5, -5, -5)], [(-6, -5, -5)], [(-7, -5, -5)], 2),
        ([(0, 0, 0)], [(-100, -100, -100)], [(-200, -100, -100)], 1000),
        ([(0, 0, 0)], [(-100, -100, -100)], [(-200, -100, -100)], 150),
        ([(5, 5, 5)], [(4, 5, 5)], [(5, 5, 5)], 10),
        ([(4, 5, 5)], [(5, 5, 5)], [(3, 5, 5)], 10),
        ([(5, 5, 5)], [(5, 4, 5)], [(5, 3, 5)], 2),
        ([(5, 5, 5)], [(5, 4, 5)], [(5, 3, 5)], 1),
        ([(5, 5, 5)], [(5, 5, 4)], [(5, 5, 3)], 1),
        ([(5, 5, 5)], [(5, 5, 4)], [(5, 5, 3)], 2),
    ]
    for _ in range(15):
        def rand_point():
            return tuple(rng.randint(-2, 2) for _ in range(3))
        a_pts = [rand_point() for _ in range(rng.randint(0, 3))]
        b_pts = [rand_point() for _ in range(rng.randint(0, 3))]
        c_pts = [rand_point() for _ in range(rng.randint(0, 3))]
        cases.append((a_pts, b_pts, c_pts, rng.randint(0, 3)))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1000
        a_pts = [tuple(rng.randint(0, 20) for _ in range(3)) for _ in range(n)]
        b_pts = [tuple(rng.randint(0, 20) for _ in range(3)) for _ in range(n)]
        c_pts = [tuple(rng.randint(0, 20) for _ in range(3)) for _ in range(n)]
        cases.append((a_pts, b_pts, c_pts, rng.randint(1, 4)))
    return cases
