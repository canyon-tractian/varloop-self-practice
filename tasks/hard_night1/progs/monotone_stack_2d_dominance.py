SPEC = '''
monotone_stack_2d_dominance(points)

Given a list `points` of n 2D integer points `(x, y)`, return a list of length n.
For each index i, return a two-element list `[left_index, right_index]`.

Definitions, with strict inequalities and i != j:
- `j` is left-x-dominated for `i` when `x_j < x_i` and `y_j > y_i`.
  `left_index` is the index of the leftmost such `j`: smallest `x_j`; ties in `x_j` are broken by smaller index. If no such `j` exists, use `None`.
- `j` is right-y-dominated for `i` when `x_j > x_i` and `y_j < y_i`.
  `right_index` is the index of the rightmost such `j`: largest `x_j`; ties in `x_j` are broken by smaller index. If no such `j` exists, use `None`.

Input limits: 0 <= n <= 200000; coordinates are integers in [-10^9, 10^9].
The solution must handle the largest sizes in about a second and use linear worst-case space.

Worked example:
points = [(1, 10), (2, 5), (3, 8), (4, 1)]
return = [[None, 3], [0, 3], [0, 3], [0, None]]
'''

ENTRY = "monotone_stack_2d_dominance"

def brute(points):
    n = len(points)
    result = []
    for i in range(n):
        xi, yi = points[i]
        best_left = None
        best_left_key = None
        best_right = None
        best_right_key = None
        for j in range(n):
            if i == j:
                continue
            xj, yj = points[j]
            if xj < xi and yj > yi:
                key = (xj, j)
                if best_left_key is None or key < best_left_key:
                    best_left_key = key
                    best_left = j
            if xj > xi and yj < yi:
                key = (-xj, j)
                if best_right_key is None or key < best_right_key:
                    best_right_key = key
                    best_right = j
        result.append([best_left, best_right])
    return result

def gen_small(rng):
    points_list = [
        [],
        [(0, 0)],
        [(5, 5)],
        [(0, 10), (1, 1)],
        [(1, 1), (0, 10)],
        [(0, 0), (0, 1)],
        [(0, 1), (0, 0)],
        [(0, 5), (1, 5)],
        [(0, 5), (1, 4)],
        [(0, 5), (1, 6)],
        [(0, 0), (0, 0)],
        [(-10**9, -10**9), (10**9, 10**9)],
        [(10**9, 10**9), (-10**9, -10**9)],
        [(0, 5), (1, 5), (2, 5)],
        [(0, 5), (1, 4), (2, 3)],
        [(0, 3), (1, 4), (2, 5)],
        [(0, 5), (1, 1), (2, 5)],
        [(0, 1), (1, 5), (2, 1)],
        [(0, 10), (1, 9), (2, 8), (3, 7)],
        [(0, 7), (1, 8), (2, 9), (3, 10)],
        [(0, 5), (1, 9), (2, 1), (3, 9)],
        [(0, 9), (1, 1), (2, 9), (3, 1)],
        [(0, 5), (1, 5), (2, 5), (3, 5)],
        [(0, 1), (1, 2), (2, 3), (3, 4)],
        [(0, 4), (1, 3), (2, 2), (3, 1)],
        [(0, 0), (1, 1), (2, 0), (3, 1)],
        [(5, 5), (5, 1), (5, 9)],
        [(1, 9), (2, 1), (3, 9), (4, 1)],
        [(2, 5), (1, 9), (3, 1)],
        [(0, 2), (1, 2), (2, 2), (3, 2)],
    ]
    return [(points,) for points in points_list]

def gen_large(rng):
    n = 200000
    random_points = [
        (rng.randint(-10**9, 10**9), rng.randint(-10**9, 10**9))
        for _ in range(n)
    ]
    increasing_x_points = [
        (i, rng.randint(-10**9, 10**9))
        for i in range(n)
    ]
    tied_x_points = [
        (i % 1000, rng.randint(-10**9, 10**9))
        for i in range(n)
    ]
    return [(random_points,), (increasing_x_points,), (tied_x_points,)]
