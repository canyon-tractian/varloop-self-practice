import random

SPEC = '''
two_row_greedy_conflict_frequency(rows, cols, row_target, col_target, row_weight_target, col_weight_target)

rows is a list of n binary strings, each of length m.
cols is a list of m binary strings, each of length n.
row_target is a binary string of length m.
col_target is a binary string of length n.
row_weight_target is an integer R, between 0 and 2*m.
col_weight_target is an integer C, between 0 and 2*n.

A binary string's weight is the number of '1' characters.
The xor of two equal-length binary strings is the string whose characters are '1' exactly where the two input characters differ.
The hamming distance between two equal-length binary strings is the number of positions where they differ.

Choose two distinct rows i < j and two distinct columns p < q.
The chosen rows must conflict: the hamming distance between rows[i] and rows[j] is odd.
The chosen columns must conflict: the hamming distance between cols[p] and cols[q] is odd.
Frequency constraints: weight(rows[i]) + weight(rows[j]) == R and weight(cols[p]) + weight(cols[q]) == C.
Discrepancy is hamming_distance(xor(rows[i], rows[j]), row_target) + hamming_distance(xor(cols[p], cols[q]), col_target).

Return a tuple (row_pair, col_pair, discrepancy), where row_pair = (i, j), col_pair = (p, q), with i < j and p < q.
If multiple choices achieve the minimum discrepancy, return the lexicographically smallest row_pair, then the lexicographically smallest col_pair.
If no choice satisfies all constraints, return None.

Input size limits: 0 <= n, m <= 80. The solution must handle n = m = 80 in about a second.

Worked example:
rows = ['00', '01']
cols = ['00', '10']
row_target = '01'
col_target = '10'
row_weight_target = 1
col_weight_target = 1
Returns ((0, 1), (0, 1), 0).
'''

ENTRY = "two_row_greedy_conflict_frequency"

def brute(rows, cols, row_target, col_target, row_weight_target, col_weight_target):
    n = len(rows)
    m = len(rows[0]) if rows else 0
    best = None
    for i in range(n):
        for j in range(i + 1, n):
            if len(rows[i]) != m or len(rows[j]) != m:
                continue
            row_dist = 0
            row_xor = []
            for k in range(m):
                if rows[i][k] != rows[j][k]:
                    row_dist += 1
                    row_xor.append('1')
                else:
                    row_xor.append('0')
            if row_dist % 2 == 0:
                continue
            row_w = sum(1 for ch in rows[i] if ch == '1') + sum(1 for ch in rows[j] if ch == '1')
            if row_w != row_weight_target:
                continue
            row_xor = ''.join(row_xor)
            row_disc = sum(1 for k in range(m) if row_xor[k] != row_target[k])
            for p in range(m):
                for q in range(p + 1, m):
                    if len(cols[p]) != n or len(cols[q]) != n:
                        continue
                    col_dist = 0
                    col_xor = []
                    for k in range(n):
                        if cols[p][k] != cols[q][k]:
                            col_dist += 1
                            col_xor.append('1')
                        else:
                            col_xor.append('0')
                    if col_dist % 2 == 0:
                        continue
                    col_w = sum(1 for ch in cols[p] if ch == '1') + sum(1 for ch in cols[q] if ch == '1')
                    if col_w != col_weight_target:
                        continue
                    col_xor = ''.join(col_xor)
                    col_disc = sum(1 for k in range(n) if col_xor[k] != col_target[k])
                    candidate = ((i, j), (p, q), row_disc + col_disc)
                    key = (candidate[2], candidate[0], candidate[1])
                    if best is None or key < best[0]:
                        best = (key, candidate)
    return None if best is None else best[1]

def gen_small(rng):
    cases = [
        ([], [], '', '', 0, 0),
        (['1'], ['1'], '1', '1', 1, 1),
        (['00', '01'], ['00', '10'], '01', '10', 1, 1),
        (['00', '11', '01'], ['00', '11', '01'], '01', '10', 2, 2),
        (['111', '000'], ['111', '000'], '000', '000', 3, 3),
        (['000', '000', '000'], ['000', '000', '000'], '000', '000', 0, 0),
        (['111', '111', '111'], ['111', '111', '111'], '111', '111', 6, 6),
        (['01', '10', '11'], ['01', '10', '11'], '11', '11', 2, 2),
        (['0', '1'], ['0', '1'], '1', '1', 1, 1),
        (['0', '1'], ['0', '1'], '0', '0', 1, 1),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 4)
        m = rng.randint(0, 4)
        rows = [''.join(rng.choice('01') for _ in range(m)) for _ in range(n)]
        cols = [''.join(rng.choice('01') for _ in range(n)) for _ in range(m)]
        row_target = ''.join(rng.choice('01') for _ in range(m))
        col_target = ''.join(rng.choice('01') for _ in range(n))
        r = rng.randint(0, 2 * m) if m > 0 else 0
        c = rng.randint(0, 2 * n) if n > 0 else 0
        cases.append((rows, cols, row_target, col_target, r, c))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 80
        m = 80
        rows = [''.join(rng.choice('01') for _ in range(m)) for _ in range(n)]
        cols = [''.join(rng.choice('01') for _ in range(n)) for _ in range(m)]
        row_target = ''.join(rng.choice('01') for _ in range(m))
        col_target = ''.join(rng.choice('01') for _ in range(n))
        i, j = rng.sample(range(n), 2)
        p, q = rng.sample(range(m), 2)
        r = sum(1 for ch in rows[i] if ch == '1') + sum(1 for ch in rows[j] if ch == '1')
        c = sum(1 for ch in cols[p] if ch == '1') + sum(1 for ch in cols[q] if ch == '1')
        cases.append((rows, cols, row_target, col_target, r, c))
    return cases
