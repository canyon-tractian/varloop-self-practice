SPEC = '''
count_canonical_cyclic_identities(mul, target)

You are given a finite semigroup table `mul`: an n x n list of lists of ints, where `mul[i][j]` is the product of element i and element j. The table is associative. `target` is a list of distinct ints in {0, ..., n-1}; these are the elements whose product is acceptable, i.e. the required identity class.

Consider ordered triples (a, b, c) of elements. Their product is mul[mul[a][b]][c]. Two ordered triples are the same cyclic subsequence when one is a cyclic rotation of the other: (a, b, c), (b, c, a), and (c, a, b) are identified. Reversal is not identified. Count the number of distinct cyclic subsequences whose product belongs to `target`. Sequences with repeated elements are allowed. Return an int.

Input limits: 1 <= n <= 1200. `target` contains distinct element indices. The required length is always 3. A correct solution must handle the largest allowed cases in about one second.

Worked example: mul = [[0, 1], [1, 0]], target = [0]. The acceptable triples have even parity. The distinct cyclic classes are (0, 0, 0) and (0, 1, 1) up to rotation, so the function returns 2.
'''

ENTRY = "count_canonical_cyclic_identities"

def brute(mul, target):
    n = len(mul)
    allowed = set(target)
    seen = set()
    for a in range(n):
        for b in range(n):
            ab = mul[a][b]
            for c in range(n):
                if mul[ab][c] in allowed:
                    rotations = ((a, b, c), (b, c, a), (c, a, b))
                    seen.add(min(rotations))
    return len(seen)

def gen_small(rng):
    cases = []
    cases.append(([[0]], []))
    cases.append(([[0]], [0]))

    tables2 = [
        [[0, 1], [1, 0]],  # cyclic group Z2
        [[0, 0], [1, 1]],  # left zero semigroup
        [[0, 1], [0, 1]],  # right zero semigroup
        [[0, 0], [0, 0]],  # constant 0
        [[1, 1], [1, 1]],  # constant 1
        [[0, 1], [1, 1]],  # max semilattice
        [[0, 0], [0, 1]],  # min semilattice
    ]
    targets2 = [[], [0], [1], [0, 1]]
    for table in tables2:
        for target in targets2:
            cases.append((table, target))

    tables3 = [
        [[0, 1, 2], [1, 2, 0], [2, 0, 1]],  # cyclic group Z3
        [[0, 0, 0], [1, 1, 1], [2, 2, 2]],  # left zero semigroup
        [[0, 1, 2], [0, 1, 2], [0, 1, 2]],  # right zero semigroup
        [[0, 0, 0], [0, 0, 0], [0, 0, 0]],  # constant 0
        [[2, 2, 2], [2, 2, 2], [2, 2, 2]],  # constant 2
        [[0, 1, 2], [1, 1, 2], [2, 2, 2]],  # max semilattice
        [[0, 0, 0], [0, 1, 1], [0, 1, 2]],  # min semilattice
    ]
    targets3 = [[], [0], [1], [2], [0, 1, 2]]
    for table in tables3:
        for target in targets3:
            cases.append((table, target))

    return cases

def gen_large(rng):
    n = 1200
    cyclic = [[(i + j) % n for j in range(n)] for i in range(n)]
    left_zero = [[i for j in range(n)] for i in range(n)]
    constant = [[123 for j in range(n)] for i in range(n)]
    return [
        (cyclic, list(range(0, n, 2))),
        (left_zero, [0, 1, n - 1]),
        (constant, [123]),
    ]
