SPEC = '''
modular_permutation_count_by_cycle_types(n, m, forbidden, lo, hi)

Count labeled permutations of n items 0..n-1. Item i has residue r(i)=i mod m.
A permutation is given by p(i), the image of i. Its cycles are the usual cycles of p.

For a forbidden cut c, where 0 <= c <= m-2, the left side is residues 0..c and the right side is residues c+1..m-1. A cycle crosses c if it contains at least one item from the left side and at least one item from the right side.

Return the number of permutations such that:
1. Every cycle length is between lo and hi inclusive.
2. No cycle crosses any cut listed in forbidden.

Input limits: 0 <= n <= 16, 1 <= m <= 4, forbidden is a list of integers from 0..m-2 with no duplicates, and 1 <= lo <= hi. For n=16 the count must be produced in about one second.

Worked example:
modular_permutation_count_by_cycle_types(3, 2, [0], 1, 2) == 2
'''

ENTRY = "modular_permutation_count_by_cycle_types"

def brute(n, m, forbidden, lo, hi):
    if n == 0:
        return 1

    def cycles_of(p):
        seen = [False] * n
        cycles = []
        for i in range(n):
            if seen[i]:
                continue
            cyc = []
            j = i
            while not seen[j]:
                seen[j] = True
                cyc.append(j)
                j = p[j]
            cycles.append(cyc)
        return cycles

    def crosses(cyc, c):
        left = any((i % m) <= c for i in cyc)
        right = any((i % m) > c for i in cyc)
        return left and right

    total = 0
    for p in itertools.permutations(range(n)):
        ok = True
        for cyc in cycles_of(p):
            if not (lo <= len(cyc) <= hi):
                ok = False
                break
            for c in forbidden:
                if crosses(cyc, c):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            total += 1
    return total

def gen_small(rng):
    return [
        (0, 1, [], 1, 1),
        (1, 1, [], 1, 1),
        (1, 2, [], 1, 1),
        (2, 1, [], 1, 2),
        (2, 2, [0], 1, 2),
        (2, 2, [0], 2, 2),
        (3, 2, [0], 1, 2),
        (3, 2, [0], 1, 3),
        (3, 2, [], 1, 2),
        (3, 3, [], 1, 3),
        (4, 2, [0], 1, 2),
        (4, 2, [0], 2, 2),
        (4, 2, [0], 2, 3),
        (4, 3, [0, 1], 1, 2),
        (4, 3, [0], 2, 2),
        (5, 2, [0], 1, 2),
        (5, 2, [0], 2, 3),
        (5, 3, [0, 1], 1, 2),
        (5, 3, [0, 1], 2, 2),
        (6, 2, [0], 1, 2),
        (6, 2, [0], 2, 3),
        (6, 3, [0, 1], 1, 2),
        (6, 3, [0, 1], 2, 3),
        (6, 4, [0, 1, 2], 1, 2),
        (6, 4, [0, 1, 2], 2, 2),
        (6, 4, [0, 1, 2], 3, 3),
        (5, 4, [0, 1, 2], 1, 2),
        (4, 4, [0, 1, 2], 1, 2),
        (3, 4, [0, 1, 2], 1, 2),
        (2, 3, [0, 1], 1, 2),
        (1, 3, [0, 1], 1, 1),
    ]

def gen_large(rng):
    return [
        (16, 3, [0, 1], 2, 3),
        (16, 4, [0, 1, 2], 2, 4),
        (16, 2, [0], 3, 4),
    ]
