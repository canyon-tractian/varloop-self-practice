SPEC = '''
binary_matrix_xor_constantity_submatrix: Find the largest submatrix whose XOR of bits equals a prescribed value under row-column frequency limits.

Signature:
    binary_matrix_xor_constantity_submatrix(A, T, R, C)

Input:
    A is an n by m binary matrix, where 0 <= n, m <= 100 and every entry is 0 or 1.
    T is either 0 or 1.
    R is an integer with 0 <= R <= m.
    C is an integer with 0 <= C <= n.

Definitions:
    A submatrix is a contiguous block of rows i through j and columns p through q, inclusive.
    For a selected row, the selected segment is A[row][p:q+1].
    The XOR of the bits in that segment is the parity of the number of 1s in the segment.
    The row frequency of that segment is the number of 1s in it.
    The column frequency of a selected column is the number of 1s in that column over the selected rows.

A submatrix is valid iff:
    For every selected row, the XOR of the selected segment equals T.
    For every selected row, the row frequency of the selected segment is at most R.
    For every selected column, the column frequency is at most C.

Return the maximum possible area of a valid submatrix, that is (j-i+1)*(q-p+1). Return 0 if no valid nonempty submatrix exists.

Input size limits:
    0 <= n, m <= 100.
    T in {0, 1}.
    0 <= R <= m.
    0 <= C <= n.
    The largest cases have n = m = 100 and must be handled in about a second.

Worked example:
    A = [[1, 1],
         [1, 1]]
    T = 0, R = 2, C = 2
    Each row has two 1s, so its XOR is 0 and its row frequency is 2 <= R.
    Each column has two 1s, so its column frequency is 2 <= C.
    The whole 2 by 2 submatrix is valid and has area 4.
    Return 4.
'''

ENTRY = "binary_matrix_xor_constantity_submatrix"

def brute(A, T, R, C):
    n = len(A)
    m = len(A[0]) if n else 0
    best = 0
    for i in range(n):
        for j in range(i, n):
            rows = A[i:j + 1]
            for p in range(m):
                for q in range(p, m):
                    area = (j - i + 1) * (q - p + 1)
                    if area <= best:
                        continue
                    ok = True
                    for row in rows:
                        seg = row[p:q + 1]
                        ones = sum(seg)
                        if ones % 2 != T:
                            ok = False
                            break
                        if ones > R:
                            ok = False
                            break
                    if not ok:
                        continue
                    for col in range(p, q + 1):
                        cnt = 0
                        for row in rows:
                            cnt += row[col]
                        if cnt > C:
                            ok = False
                            break
                    if ok:
                        best = area
    return best

def gen_small(rng):
    fixed = [
        ([], 0, 0, 0),
        ([[]], 0, 0, 0),
        ([[0]], 0, 0, 0),
        ([[1]], 0, 0, 0),
        ([[1]], 1, 0, 0),
        ([[1]], 1, 1, 1),
        ([[1]], 1, 1, 0),
        ([[0, 0], [0, 0]], 0, 0, 0),
        ([[1, 1], [1, 1]], 0, 2, 2),
        ([[1, 1], [1, 1]], 0, 2, 1),
        ([[1, 0], [0, 1]], 0, 1, 1),
        ([[1, 0], [0, 1]], 1, 1, 1),
        ([[1, 1], [1, 1]], 1, 2, 2),
        ([[1, 0, 1]], 0, 2, 1),
        ([[1, 0, 1]], 0, 1, 1),
        ([[1, 0, 1]], 1, 2, 1),
        ([[0, 1, 0]], 1, 1, 1),
        ([[1, 1, 1]], 1, 3, 1),
        ([[1, 1, 1]], 0, 3, 1),
        ([[1, 1, 1]], 1, 2, 1),
        ([[1, 1, 1]], 1, 3, 2),
        ([[1, 1, 1]], 1, 3, 3),
    ]
    out = list(fixed)
    while len(out) < 28:
        n = rng.randint(0, 3)
        m = rng.randint(0, 3)
        A = [[rng.randint(0, 1) for _ in range(m)] for _ in range(n)]
        T = rng.randint(0, 1)
        R = rng.randint(0, m)
        C = rng.randint(0, n)
        out.append((A, T, R, C))
    return out

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 100
        m = 100
        A = [[rng.randint(0, 1) for _ in range(m)] for _ in range(n)]
        T = rng.randint(0, 1)
        R = 50
        C = 50
        out.append((A, T, R, C))
    return out
