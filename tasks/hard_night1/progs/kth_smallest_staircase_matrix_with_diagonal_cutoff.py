SPEC = '''
kth_smallest_staircase_matrix_with_diagonal_cutoff(matrix, cutoff, k)

Given an n by n matrix of nonnegative integers that is weakly monotonic along rows and columns:
- for every row i and every j < n - 1, matrix[i][j] <= matrix[i][j + 1];
- for every column j and every i < n - 1, matrix[i][j] <= matrix[i + 1][j].

A diagonal cutoff is an integer cutoff with 0 <= cutoff < n. Keep only cells (i, j) such that j - i >= cutoff. Let k be a valid index, 1 <= k <= number of kept cells.

Return the kth smallest kept cell value in nondecreasing order. Invalid k is not tested.

Input size limits: n is at most 2500, values are nonnegative integers up to 10^9, and k is always valid. A solution must handle the largest sizes in about a second.

Worked example:
kth_smallest_staircase_matrix_with_diagonal_cutoff([[1, 2, 4], [2, 3, 5], [4, 5, 6]], 1, 2) == 4
Reason: cutoff 1 keeps (0, 1) = 2, (0, 2) = 4, and (1, 2) = 5; sorted values are [2, 4, 5], and the 2nd smallest is 4.
'''

ENTRY = "kth_smallest_staircase_matrix_with_diagonal_cutoff"

def brute(matrix, cutoff, k):
    n = len(matrix)
    vals = []
    for i in range(n):
        row = matrix[i]
        for j in range(n):
            if j - i >= cutoff:
                vals.append(row[j])
    if not isinstance(k, int) or k < 1 or k > len(vals):
        return None
    remaining = list(vals)
    answer = None
    for _ in range(k):
        m = remaining[0]
        for v in remaining[1:]:
            if v < m:
                m = v
        for idx, v in enumerate(remaining):
            if v == m:
                del remaining[idx]
                break
        answer = m
    return answer

def gen_small(rng):
    cases = []
    for n in (1, 2, 3, 4):
        A = [[min(i, j) for j in range(n)] for i in range(n)]
        for c in range(n):
            count = sum(max(0, n - i - c) for i in range(n))
            ks = sorted({1, (count + 1) // 2, count})
            for k in ks:
                cases.append((A, c, k))
    cases.append(([[0, 0, 0], [0, 0, 0], [0, 0, 0]], 0, 6))
    cases.append(([[7, 7, 7], [7, 7, 7], [7, 7, 7]], 1, 2))
    cases.append(([[100, 100, 100], [100, 100, 100], [100, 100, 100]], 0, 6))
    cases.append(([[0, 5, 5], [5, 5, 5], [5, 5, 5]], 1, 1))
    cases.append(([[1, 2, 2], [2, 2, 3], [2, 3, 3]], 2, 1))
    cases.append(([[2, 2, 3], [2, 3, 3], [3, 3, 3]], 1, 2))
    cases.append(([[0, 1, 2], [1, 2, 3], [2, 3, 4]], 0, 6))
    cases.append(([[0, 0, 5], [0, 5, 5], [5, 5, 5]], 1, 2))
    cases.append(([[3, 3, 3], [3, 4, 4], [3, 4, 5]], 1, 2))
    cases.append(([[5, 6, 6], [6, 6, 7], [6, 7, 7]], 0, 6))
    cases.append(([[1, 1, 2], [1, 2, 2], [2, 2, 2]], 1, 3))
    cases.append(([[4, 4, 4], [4, 4, 4], [4, 4, 4]], 2, 1))
    cases.append(([[0, 9, 9], [9, 9, 9], [9, 9, 9]], 2, 1))
    cases.append(([[8, 8, 8], [8, 8, 8], [8, 8, 8]], 1, 3))
    return cases

def gen_large(rng):
    n = 2500
    A = [[min(i, j) for j in range(n)] for i in range(n)]
    cases = []
    for c in (0, 1, 1000):
        count = 0
        for i in range(n):
            rem = n - i - c
            if rem > 0:
                count += rem
        k = count // 2 + 1
        cases.append((A, c, k))
    return cases
