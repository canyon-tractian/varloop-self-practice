SPEC = '''
count_kth_neighbors_under_column_order_and_xor(matrix, k, forbidden)

You are given a rectangular matrix of nonnegative integers, an integer k >= 0, and a list of forbidden nonnegative integers.

Cells are ordered column-major: all rows in column 0 from top to bottom, then all rows in column 1, and so on. A pair of entries means two distinct cells. The L-infinity distance between cells (i1, j1) and (i2, j2) is max(abs(i1 - i2), abs(j1 - j2)).

Return the number of unordered pairs of distinct cells whose L-infinity distance is exactly k and whose XOR of the two entry values is present in forbidden. Each pair is counted once, equivalently only when the earlier cell in column-major order is the first cell of the pair. If k = 0, return 0.

Input size limits: matrix has at most 1000 rows and 1000 columns; k is at most 20; forbidden has at most 100 integers; entries and forbidden values are in [0, 2^31 - 1]. A correct solution must handle the largest sizes in about a second.

Worked example:
matrix = [[1, 2], [3, 4]]
k = 1
forbidden = [3]
Returns 1, because only the pair (cell (0, 0), cell (0, 1)) has L-infinity distance 1 and 1 XOR 2 = 3.
'''

ENTRY = "count_kth_neighbors_under_column_order_and_xor"

def brute(matrix, k, forbidden):
    cells = []
    for i, row in enumerate(matrix):
        for j, value in enumerate(row):
            cells.append((i, j, value))
    forbidden_set = set(forbidden)
    count = 0
    for a in range(len(cells)):
        i1, j1, v1 = cells[a]
        for b in range(a + 1, len(cells)):
            i2, j2, v2 = cells[b]
            if max(abs(i1 - i2), abs(j1 - j2)) != k:
                continue
            if (v1 ^ v2) in forbidden_set:
                count += 1
    return count

def gen_small(rng):
    return [
        ([], 1, []),
        ([[]], 1, [0]),
        ([[5]], 1, [0]),
        ([[5]], 0, [5]),
        ([[1, 2], [3, 4]], 1, [3]),
        ([[1, 2], [3, 4]], 1, []),
        ([[1, 2], [3, 4]], 1, [3, 2, 5, 1, 6, 7]),
        ([[0, 0], [0, 0]], 1, [0]),
        ([[7, 7], [7, 7]], 1, [0]),
        ([[2**31 - 1, 2**31 - 1]], 1, [0]),
        ([[0, 2**31 - 1]], 1, [2**31 - 1]),
        ([[1, 2, 3], [4, 5, 6]], 2, [2]),
        ([[1, 2, 3], [4, 5, 6]], 3, [0]),
        ([[1, 2], [3, 4], [5, 6]], 2, [4]),
        ([[1, 2, 3, 4]], 2, [2, 6]),
        ([[1, 2, 3, 4]], 1, [3]),
        ([[1, 2, 3, 4]], 1, [3, 1, 7]),
        ([[5, 5, 5], [5, 5, 5]], 1, [0]),
        ([[1, 2, 3], [4, 5, 6]], 1, [0]),
        ([[1, 2], [3, 4], [5, 6], [7, 8]], 2, [0]),
        ([[9, 9], [9, 9], [9, 9]], 2, [0]),
        ([[1, 2, 3, 4, 5]], 2, [0]),
        ([[1, 2, 3, 4, 5]], 4, [4]),
        ([[2**31 - 1, 0], [0, 2**31 - 1]], 1, [2**31 - 1]),
        ([[1, 2, 3, 4, 5, 6]], 3, [0]),
        ([[3, 1, 4, 1, 5, 9]], 2, [6]),
        ([[2, 4, 6, 8]], 2, [6, 14]),
        ([[1, 3, 5, 7]], 1, [2, 6, 10]),
        ([[8, 4, 2, 1]], 3, [9]),
        ([[10, 20, 30, 40]], 2, [30]),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        matrix = [[rng.randint(0, 2**31 - 1) for _ in range(1000)] for _ in range(1000)]
        forbidden = [rng.randint(0, 2**31 - 1) for _ in range(100)]
        cases.append((matrix, 20, forbidden))
    return cases
