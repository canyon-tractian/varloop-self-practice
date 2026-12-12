SPEC = '''
xor_zero_basis_rank_count(columns, target)

Given a list `columns` of binary vectors, each vector is a string of '0' and '1' of equal length n, count the subsets of column indices whose bitwise XOR is the zero vector and whose column rank over GF(2) is at least `target`.

Return an integer: the number of subsets. The empty subset has XOR zero and rank 0, so it is counted when `target <= 0`. If `target > n`, return 0.

Rank is the usual GF(2) rank of the selected vectors. Subsets are counted by column indices, not by distinct vector values.

Input limits: n is 0..6, m = len(columns) is 0..300, and target is an integer from 0 to n+1. The largest cases have n = 6 and m = 300; a correct solution must handle all three large cases in about a second.

Worked example:
xor_zero_basis_rank_count(['101', '010', '111'], 2) == 1
because only the full set has XOR zero and rank 2.
'''

ENTRY = "xor_zero_basis_rank_count"

def brute(columns, target):
    m = len(columns)
    n = len(columns[0]) if m else 0
    count = 0
    for mask in range(1 << m):
        xor = [0] * n
        basis = [0] * n
        rank = 0
        for i in range(m):
            if not ((mask >> i) & 1):
                continue
            v = int(columns[i], 2)
            for j in range(n):
                xor[j] ^= (v >> j) & 1
            x = v
            for j in range(n):
                if (x >> j) & 1:
                    if basis[j] == 0:
                        basis[j] = x
                        rank += 1
                        break
                    x ^= basis[j]
        if all(bit == 0 for bit in xor) and rank >= target:
            count += 1
    return count

def gen_small(rng):
    return [
        ([], 0),
        ([], 1),
        (['000'], 0),
        (['000'], 1),
        (['111'], 0),
        (['111'], 1),
        (['101', '101'], 0),
        (['101', '101'], 1),
        (['101', '010'], 0),
        (['101', '010', '111'], 0),
        (['101', '010', '111'], 2),
        (['101', '010', '111'], 3),
        (['100', '010', '001'], 2),
        (['100', '010', '001'], 3),
        (['100', '010', '001', '111'], 3),
        (['100', '010', '001', '111'], 2),
        (['110', '011', '101'], 2),
        (['110', '011', '101'], 3),
        (['110', '011', '101', '000'], 2),
        (['110', '011', '101', '000'], 3),
        (['001', '010', '100', '111', '000'], 3),
        (['001', '010', '100', '111', '000'], 4),
        (['111', '111', '111'], 0),
        (['111', '111', '111'], 1),
        (['111', '111', '111'], 2),
        (['001', '001', '010'], 1),
        (['001', '001', '010'], 2),
        (['100', '100', '100', '100'], 0),
        (['100', '100', '100', '100'], 1),
        (['100', '010', '001', '110'], 2),
    ]

def gen_large(rng):
    cases = []
    for target in (3, 4, 6):
        columns = [format(rng.getrandbits(6), '06b') for _ in range(300)]
        cases.append((columns, target))
    return cases
