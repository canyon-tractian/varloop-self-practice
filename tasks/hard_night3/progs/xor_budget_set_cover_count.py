import random

SPEC = '''
xor_budget_set_cover_count(n, sets, budgets)

You are given n target elements numbered 0 through n-1. `sets` is a list of tuples
`(weight, covered_mask)`, where `weight` is 0 or 1 and `covered_mask` is an integer whose
bit j is set exactly when the set covers element j. `budgets` is a list of n integers,
each 0 or 1.

Choose a collection of sets. Every target element must be covered at least once. For each
element j, compute the xor of the weights of the chosen sets that cover j. That xor must be
less than or equal to `budgets[j]`.

Return the number of minimum-cardinality collections of sets that satisfy all of these
conditions. If no collection satisfies them, return 0.

Input size limits: 0 <= n <= 10, 0 <= len(sets) <= 80, weights are 0 or 1, budgets are 0 or 1.
The solution must handle the largest allowed sizes in about a second.

Worked example:
n = 2
sets = [(1, 1), (1, 2), (1, 3)]
budgets = [1, 1]

The set with covered_mask 3 covers both elements and has weight 1. Its xor contribution to
each element is 1, which is <= 1. Thus a one-set cover exists and no zero-set cover exists.
There is exactly one such one-set cover, so the return value is 1.
'''

ENTRY = "xor_budget_set_cover_count"


def brute(n, sets, budgets):
    m = len(sets)
    full = (1 << n) - 1
    best = None
    count = 0

    for mask in range(0, 1 << m):
        covered = 0
        xors = [0] * n
        chosen = 0

        for i in range(m):
            if (mask >> i) & 1:
                weight, covered_mask = sets[i]
                chosen += 1
                covered |= covered_mask
                bits = covered_mask
                while bits:
                    low = bits & -bits
                    j = low.bit_length() - 1
                    xors[j] ^= weight
                    bits ^= low

        if covered != full:
            continue

        ok = True
        for j in range(n):
            if xors[j] > budgets[j]:
                ok = False
                break
        if not ok:
            continue

        if best is None or chosen < best:
            best = chosen
            count = 1
        elif chosen == best:
            count += 1

    return 0 if best is None else count


def gen_small(rng):
    tuples = [
        (0, [], []),
        (1, [(0, 1)], [0]),
        (1, [(1, 1)], [0]),
        (1, [(1, 1)], [1]),
        (2, [(1, 1), (1, 2), (1, 3)], [1, 1]),
        (2, [(0, 1), (0, 2), (1, 3)], [0, 0]),
        (2, [(1, 1), (1, 2), (1, 3)], [0, 1]),
        (2, [(0, 1), (1, 2), (1, 3)], [0, 0]),
        (2, [(0, 1), (0, 2), (1, 3)], [0, 1]),
        (3, [(0, 1), (0, 2), (0, 4)], [0, 0, 0]),
        (3, [(1, 7)], [1, 1, 1]),
        (3, [(1, 7)], [0, 1, 1]),
        (2, [(1, 1), (1, 1), (1, 2)], [1, 1]),
        (2, [(1, 3), (1, 3)], [1, 1]),
        (4, [(0, 1), (0, 2), (0, 4), (0, 8)], [0, 0, 0, 0]),
        (4, [(1, 15)], [1, 1, 1, 1]),
        (4, [(1, 15)], [0, 1, 1, 1]),
        (3, [(0, 1), (0, 2), (0, 4), (1, 3)], [0, 0, 0]),
        (3, [(0, 1), (0, 2), (0, 4), (1, 6)], [0, 0, 0]),
        (3, [(0, 1), (0, 2), (0, 4), (1, 5)], [0, 0, 0]),
        (3, [(0, 1), (0, 2), (0, 4), (1, 7)], [0, 0, 0]),
        (3, [(0, 1), (0, 2), (0, 4), (1, 3), (1, 5), (1, 6)], [0, 0, 0]),
        (2, [(0, 3)], [0, 0]),
        (2, [(1, 3)], [1, 1]),
        (2, [(1, 3)], [0, 1]),
        (2, [(1, 3)], [1, 0]),
        (2, [(1, 3)], [0, 0]),
        (2, [(0, 1), (0, 2), (0, 3)], [0, 0]),
        (2, [(0, 1), (0, 2), (1, 3)], [1, 1]),
        (2, [(1, 1), (1, 2), (0, 3)], [1, 1]),
        (3, [(1, 1), (1, 2), (1, 4), (1, 3), (1, 5), (1, 6), (1, 7)], [1, 1, 1]),
        (3, [(1, 1), (1, 2), (1, 4), (1, 3), (1, 5), (1, 6), (1, 7)], [0, 1, 1]),
        (3, [(0, 1), (1, 2), (1, 4), (1, 3), (1, 5), (1, 6), (1, 7)], [0, 0, 0]),
    ]

    for _ in range(40):
        n = rng.randint(0, 4)
        m = rng.randint(0, 6)
        sets = []
        for _ in range(m):
            weight = rng.randint(0, 1)
            mask = rng.randint(0, (1 << n) - 1) if n > 0 else 0
            sets.append((weight, mask))
        budgets = [rng.randint(0, 1) for _ in range(n)]
        tuples.append((n, sets, budgets))

    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 10
        sets = [(0, 1 << j) for j in range(n)]
        for _ in range(70):
            mask = rng.randint(1, (1 << n) - 1)
            sets.append((1, mask))
        budgets = [rng.randint(0, 1) for _ in range(n)]
        tuples.append((n, sets, budgets))
    return tuples
