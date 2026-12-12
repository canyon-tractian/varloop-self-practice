import random

SPEC = '''
offline_cdq_dominance_xor_tiebreak_count(records)

records is a list of n records. Each record is a tuple (x, y, t) of integers.
Return the number of ordered pairs (i, j) with 0 <= i < j < n such that record i
dominates record j.

Dominance rule:
- If (x_i, y_i) != (x_j, y_j), then i dominates j iff x_i <= x_j and y_i <= y_j.
- If (x_i, y_i) == (x_j, y_j), then i dominates j iff (t_i ^ t_j) is even,
  equivalently t_i and t_j have the same parity.

The list order matters. Return a single integer.

Input limits:
- 0 <= n <= 30000.
- 0 <= x, y, t <= 10^9.
- The solution must handle the largest inputs in about one second.

Worked example:
records = [(2, 3, 5), (1, 2, 7), (1, 2, 9), (2, 3, 6)]
offline_cdq_dominance_xor_tiebreak_count(records) == 3
'''

ENTRY = "offline_cdq_dominance_xor_tiebreak_count"


def brute(records):
    n = len(records)
    count = 0
    for i in range(n):
        xi, yi, ti = records[i]
        for j in range(i + 1, n):
            xj, yj, tj = records[j]
            if xi <= xj and yi <= yj:
                if xi == xj and yi == yj:
                    if ((ti ^ tj) % 2) == 0:
                        count += 1
                else:
                    count += 1
    return count


def gen_small(rng):
    cases = [
        [],
        [(5, 5, 7)],
        [(1, 2, 3), (1, 2, 4)],
        [(1, 2, 3), (1, 2, 5)],
        [(2, 2, 1), (1, 1, 9)],
        [(1, 1, 9), (2, 2, 1)],
        [(1, 2, 1), (1, 3, 1)],
        [(1, 2, 1), (2, 2, 1)],
        [(1, 2, 1), (1, 2, 1)],
        [(1, 2, 1), (1, 2, 2)],
        [(3, 1, 4), (1, 3, 4)],
        [(1, 1, 0), (1, 1, 2), (1, 1, 3)],
    ]
    while len(cases) < 25:
        n = rng.randint(0, 5)
        recs = [
            (rng.randint(0, 2), rng.randint(0, 2), rng.randint(0, 3))
            for _ in range(n)
        ]
        cases.append(recs)
    return [(recs,) for recs in cases]


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 30000
        recs = [
            (
                rng.randint(0, 10 ** 9),
                rng.randint(0, 10 ** 9),
                rng.randint(0, 10 ** 9),
            )
            for _ in range(n)
        ]
        cases.append((recs,))
    return cases
