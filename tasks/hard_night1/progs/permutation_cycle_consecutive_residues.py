import random
import itertools

SPEC = '''
permutation_cycle_consecutive_residues(n, m, cut)

Items are labeled 0, 1, ..., n-1. Each item i has residue i mod m. A permutation of the n items decomposes into disjoint cycles.

For a cycle, consider the set of residues of its elements. The cycle is residue-consecutive if those residues are consecutive modulo m: after sorting them cyclically, all gaps between consecutive residues are 1 except possibly one gap. A cycle crosses the forbidden cut when it contains at least one item with label < cut and at least one item with label >= cut. If cut is 0 or n, no cycle can cross the cut.

Return the exact integer number of permutations of the n items such that every cycle is residue-consecutive and no cycle crosses the cut.

Input limits: 0 <= n <= 16, 2 <= m <= 4, and 0 <= cut <= n. The solution must handle the largest sizes in about a second.

Worked example:
permutation_cycle_consecutive_residues(2, 2, 1) == 1
'''

ENTRY = "permutation_cycle_consecutive_residues"


def brute(n, m, cut):
    items = list(range(n))
    total = 0
    for perm in itertools.permutations(items):
        seen = [False] * n
        valid = True
        for start in range(n):
            if seen[start]:
                continue
            cycle = []
            j = start
            while not seen[j]:
                seen[j] = True
                cycle.append(j)
                j = perm[j]

            residues = sorted({x % m for x in cycle})
            length = len(residues)
            gaps = [(residues[(t + 1) % length] - residues[t]) % m for t in range(length)]
            if sum(1 for gap in gaps if gap > 1) > 1:
                valid = False
                break

            if 0 < cut < n and min(cycle) < cut and max(cycle) >= cut:
                valid = False
                break

        if valid:
            total += 1
    return total


def gen_small(rng):
    tuples = [
        (0, 2, 0), (0, 3, 0), (1, 2, 0), (1, 2, 1), (1, 4, 1),
        (2, 2, 0), (2, 2, 1), (2, 2, 2), (2, 3, 1),
        (3, 2, 0), (3, 2, 1), (3, 2, 2), (3, 2, 3), (3, 3, 1), (3, 3, 2),
        (4, 2, 0), (4, 2, 2), (4, 2, 4), (4, 3, 1), (4, 3, 3),
        (5, 2, 2), (5, 3, 1), (5, 3, 3), (5, 4, 2), (5, 4, 5),
        (6, 2, 3), (6, 3, 2), (6, 4, 1),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 5)
        m = rng.randint(2, 4)
        cut = rng.randint(0, n)
        tuples.append((n, m, cut))
    return tuples


def gen_large(rng):
    return [(16, 2, 8), (16, 3, 5), (16, 4, 16)]
