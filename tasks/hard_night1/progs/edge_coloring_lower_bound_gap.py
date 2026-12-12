import itertools

SPEC = '''
edge_coloring_lower_bound_gap(n, lower_bounds)

The graph is the simple cycle C_n on n vertices, with edges
e_i = (i, (i + 1) mod n) for i = 0, ..., n - 1.

The structural lower bound on the number of colors is
k = 2 if n is even, and k = 3 if n is odd.

lower_bounds is a list of length k with nonnegative integers lb[0], ..., lb[k - 1].
Decide whether there exists a proper edge coloring of C_n using exactly k colors
such that color i is used at least lb[i] times. Return True if such a coloring
exists, otherwise return False.

Rules:
- 3 <= n <= 10^9.
- len(lower_bounds) == k.
- 0 <= lb[i] <= n for every i.
- A proper edge coloring gives different colors to adjacent edges, including
  e_{n - 1} and e_0.
- The solution must handle the largest allowed sizes in about a second.

Worked example:
edge_coloring_lower_bound_gap(5, [2, 2, 1]) returns True.
'''

ENTRY = "edge_coloring_lower_bound_gap"


def brute(n, lower_bounds):
    k = 2 if n % 2 == 0 else 3
    for assignment in itertools.product(range(k), repeat=n):
        ok = True
        for i in range(n):
            if assignment[i] == assignment[(i + 1) % n]:
                ok = False
                break
        if not ok:
            continue
        counts = [0] * k
        for color in assignment:
            counts[color] += 1
        if all(counts[i] >= lower_bounds[i] for i in range(k)):
            return True
    return False


def gen_small(rng):
    return [
        (3, [1, 1, 1]),
        (3, [1, 1, 0]),
        (3, [2, 0, 0]),
        (3, [0, 0, 0]),
        (3, [1, 0, 0]),
        (4, [2, 2]),
        (4, [2, 1]),
        (4, [3, 0]),
        (4, [0, 0]),
        (4, [2, 0]),
        (5, [2, 2, 1]),
        (5, [2, 2, 2]),
        (5, [3, 0, 0]),
        (5, [2, 1, 1]),
        (5, [0, 0, 0]),
        (6, [3, 3]),
        (6, [3, 2]),
        (6, [4, 0]),
        (6, [0, 0]),
        (6, [3, 0]),
        (7, [3, 2, 2]),
        (7, [3, 3, 1]),
        (7, [4, 0, 0]),
        (7, [3, 3, 3]),
        (7, [2, 2, 2]),
        (7, [3, 3, 0]),
        (5, [2, 2, 0]),
        (4, [1, 1]),
        (6, [2, 2]),
        (7, [3, 2, 1]),
    ]


def gen_large(rng):
    return [
        (10 ** 9, [500000000, 500000000]),
        (999999999, [333333333, 333333333, 333333333]),
        (999999999, [400000000, 400000000, 300000000]),
    ]
