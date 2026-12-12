SPEC = '''
Task: minimum_collision_coloring_on_line_graphs(n, labels, wrap)

Elements 0, 1, ..., n-1 are arranged on a circle. Each element has an integer label from labels. We want to assign colors 0, 1, ..., m-1 to the elements and return the smallest possible m.

Rules:
1. Adjacent conflicts: for every i, the pair (i, (i + 1) % n) must receive different colors.
2. Wrap interactions: for every i, let j = (i + wrap) % n.
   - If j == i, skip this pair.
   - If wrap == 1 or wrap == n - 1, this is the same unordered adjacent pair already constrained by rule 1, so skip it.
   - Otherwise, if labels[i] == labels[j], the two colors may be equal; otherwise they must be different.
3. All other pairs of elements are unconstrained.

Return value: the minimum integer m >= 0 such that a valid coloring exists. For n == 0 return 0. For n == 1 return 1.

Input limits: 0 <= n <= 5000; labels is a list of n integers; for n >= 2, 0 <= wrap < n. The solution must handle the largest sizes in about a second.

Worked example:
minimum_collision_coloring_on_line_graphs(4, [7, 7, 9, 9], 2) == 4
because every pair among the four elements is forced to differ.
'''

ENTRY = "minimum_collision_coloring_on_line_graphs"


def brute(n, labels, wrap):
    from itertools import product

    if n == 0:
        return 0
    if n == 1:
        return 1

    def valid(color):
        for i in range(n):
            j = (i + 1) % n
            if color[i] == color[j]:
                return False
        if wrap == 0:
            return True
        if wrap == 1 or wrap == n - 1:
            return True
        for i in range(n):
            j = (i + wrap) % n
            if j == i:
                continue
            if labels[i] == labels[j]:
                continue
            if color[i] == color[j]:
                return False
        return True

    for m in range(1, n + 1):
        for color in product(range(m), repeat=n):
            if valid(color):
                return m
    return n


def gen_small(rng):
    return [
        (0, [], 0),
        (1, [5], 0),
        (2, [1, 2], 0),
        (2, [1, 1], 1),
        (3, [1, 2, 3], 0),
        (3, [1, 1, 1], 1),
        (3, [1, 1, 2], 2),
        (4, [1, 1, 1, 1], 0),
        (4, [1, 1, 2, 2], 2),
        (4, [1, 2, 1, 2], 2),
        (5, [1, 1, 1, 1, 1], 2),
        (5, [1, 2, 3, 4, 5], 2),
        (5, [1, 1, 2, 2, 3], 2),
        (6, [1, 1, 1, 1, 1, 1], 3),
        (6, [1, 2, 3, 4, 5, 6], 3),
        (6, [1, 1, 2, 2, 3, 3], 2),
        (6, [1, 2, 1, 2, 1, 2], 2),
        (6, [1, 2, 3, 4, 5, 6], 1),
        (6, [1, 2, 3, 4, 5, 6], 5),
        (6, [1, 2, 3, 4, 5, 6], 0),
        (4, [9, 9, 9, 9], 2),
        (4, [9, 9, 9, 8], 2),
        (5, [1, 2, 3, 4, 5], 1),
        (5, [1, 2, 3, 4, 5], 2),
        (5, [1, 2, 3, 4, 5], 3),
        (6, [1, 2, 3, 4, 5, 6], 2),
        (6, [1, 1, 1, 1, 1, 1], 2),
        (6, [1, 2, 1, 2, 1, 2], 3),
        (6, [1, 1, 1, 1, 1, 2], 3),
        (2, [7, 7], 0),
    ]


def gen_large(rng):
    return [
        (5000, list(range(5000)), 2500),
        (5000, [1] * 5000, 2),
        (5000, list(range(5000)), 2),
    ]
