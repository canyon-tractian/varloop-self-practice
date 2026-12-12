SPEC = '''
dominance_count_in_compressed_weight_grid(items)

items is a list of [x, y] pairs of integers. Compress the x values and the y values separately into increasing ranks: sort the distinct x values and assign rank 1 to the smallest, rank 2 to the next distinct value, and so on; do the same for y. Each item becomes the rank pair (rx, ry).

Count unordered pairs {i, j}, i != j, such that one item strictly coordinate-dominates the other on both axes after compression:
- item i dominates item j iff rx_i > rx_j and ry_i > ry_j;
- item j dominates item i iff rx_j > rx_i and ry_j > ry_i.

Equality in either compressed coordinate disqualifies domination. Identical items never dominate each other. Count each unordered pair once.

Return the number of dominating unordered pairs as an integer.

Input size limits: 0 <= len(items) <= 150000; -10^9 <= x, y <= 10^9. The solution must handle the largest sizes in about a second.

Worked example:
items = [[1, 1], [2, 2], [3, 3], [2, 3], [3, 2]]
Compressed ranks are the same as the values here. The dominating pairs are:
[1,1]-[2,2], [1,1]-[3,3], [1,1]-[2,3], [1,1]-[3,2], [2,2]-[3,3]
Return 5.
'''

ENTRY = "dominance_count_in_compressed_weight_grid"

def brute(items):
    n = len(items)
    count = 0
    for i in range(n):
        xi, yi = items[i]
        for j in range(i + 1, n):
            xj, yj = items[j]
            if (xi > xj and yi > yj) or (xj > xi and yj > yi):
                count += 1
    return count

def gen_small(rng):
    cases = [
        [],
        [(0, 0)],
        [(5, 5), (5, 5)],
        [(1, 1), (2, 2)],
        [(1, 2), (2, 1)],
        [(1, 1), (1, 2), (2, 1), (2, 2)],
        [(3, 4), (3, 4), (4, 5)],
        [(-2, -1), (-1, -2), (0, 0)],
        [(10, 10), (9, 9), (8, 8), (7, 7)],
        [(0, 100), (100, 0), (50, 50)],
        [(1, 2), (2, 2), (2, 3), (3, 3)],
        [(2, 2), (2, 3), (3, 2), (3, 3)],
        [(1, 1), (1, 2), (2, 1), (2, 2), (3, 3)],
        [(4, 1), (3, 2), (2, 3), (1, 4)],
        [(1, 4), (2, 3), (3, 2), (4, 1)],
        [(2, 2), (2, 2), (3, 3), (3, 3)],
        [(-5, -5), (-4, -4), (-3, -3)],
        [(7, 1), (6, 2), (5, 3), (4, 4), (3, 5)],
        [(5, 5), (4, 4), (3, 3), (2, 2), (1, 1)],
        [(1, 3), (2, 2), (3, 1), (2, 3), (3, 2)],
    ]
    for _ in range(35):
        n = rng.randint(0, 6)
        items = [(rng.randint(-2, 2), rng.randint(-2, 2)) for _ in range(n)]
        cases.append(items)
    return [(items,) for items in cases]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 140000
        items = [
            (rng.randint(-10 ** 9, 10 ** 9), rng.randint(-10 ** 9, 10 ** 9))
            for _ in range(n)
        ]
        cases.append(items)
    return [(items,) for items in cases]
