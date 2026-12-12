import random

SPEC = '''
binary_matrix_xor_constant_submatrix(A, target, row_limit, col_limit)

Given a binary matrix A of R rows and C columns, where every cell is 0 or 1,
find a contiguous submatrix (rows r1..r2 inclusive, columns c1..c2 inclusive)
that maximizes area (r2-r1+1)*(c2-c1+1).

The submatrix is valid only if every row of it contains at most row_limit ones
and every column of it contains at most col_limit ones. Its xor constant is
the XOR of all cell values in the submatrix, equivalently the parity of the
number of ones in it.

Return (height, width, area) of a valid submatrix whose xor constant equals
target. If several submatrices tie, prefer larger height, then larger width.
If no valid submatrix exists, return (0, 0, 0).

Input limits: 0 <= R, C <= 150, target in {0, 1}, and 0 <= row_limit, col_limit <= 1.
The largest test cases have R = C = 150, target = 0, row_limit = col_limit = 0;
a correct solution must finish all three large tests in about one second.
'''

ENTRY = "binary_matrix_xor_constant_submatrix"

def brute(A, target, row_limit, col_limit):
    R = len(A)
    C = len(A[0]) if R else 0
    best = (0, 0, 0)

    for r1 in range(R):
        for r2 in range(r1, R):
            for c1 in range(C):
                for c2 in range(c1, C):
                    row_counts = [0] * (r2 - r1 + 1)
                    col_counts = [0] * (c2 - c1 + 1)
                    parity = 0

                    for i in range(r1, r2 + 1):
                        row = A[i]
                        for j in range(c1, c2 + 1):
                            v = row[j]
                            if v:
                                row_counts[i - r1] += 1
                                col_counts[j - c1] += 1
                                parity ^= 1

                    if any(x > row_limit for x in row_counts):
                        continue
                    if any(x > col_limit for x in col_counts):
                        continue
                    if parity != target:
                        continue

                    h = r2 - r1 + 1
                    w = c2 - c1 + 1
                    area = h * w
                    cand = (h, w, area)

                    if (
                        cand[2] > best[2]
                        or (cand[2] == best[2] and cand[0] > best[0])
                        or (cand[2] == best[2] and cand[0] == best[0] and cand[1] > best[1])
                    ):
                        best = cand

    return best

def gen_small(rng):
    tests = [
        ([], 0, 0, 0),
        ([[]], 0, 0, 0),
        ([[0]], 0, 0, 0),
        ([[1]], 1, 1, 1),
        ([[1]], 1, 0, 0),
        ([[1]], 0, 1, 1),
        ([[0, 0], [0, 0]], 0, 0, 0),
        ([[1, 1], [1, 1]], 1, 1, 1),
        ([[0, 1], [1, 0]], 0, 1, 1),
        ([[0, 1], [1, 1]], 1, 1, 1),
        ([[0, 0, 1], [0, 0, 0], [1, 0, 0]], 0, 0, 0),
        ([[0, 1, 1], [1, 0, 1], [1, 1, 0]], 1, 1, 1),
    ]

    while len(tests) < 30:
        r = rng.randint(1, 3)
        c = rng.randint(1, 3)
        A = [[rng.randint(0, 1) for _ in range(c)] for _ in range(r)]
        target = rng.randint(0, 1)
        row_limit = rng.randint(0, 1)
        col_limit = rng.randint(0, 1)
        tests.append((A, target, row_limit, col_limit))

    return tests

def gen_large(rng):
    tests = []
    for _ in range(3):
        R = 150
        C = 150
        A = [[rng.randint(0, 1) for _ in range(C)] for _ in range(R)]
        tests.append((A, 0, 0, 0))
    return tests
