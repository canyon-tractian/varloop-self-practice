import itertools

SPEC = '''
sparse_xor_basis_kth_cutoff_batch(basis, cutoffs)

Input:
- basis: a list of m vectors over GF(2). Each vector is a list of n bits, each bit is 0 or 1.
- cutoffs: a list of t integers.

Definition:
- The xor of a subset of vectors is the bitwise xor of those vectors. The empty subset has xor 0.
- The rank of a basis vector v is the minimum size of a subset of the OTHER basis vectors whose xor equals v. If no such subset exists, rank(v) is infinity.
- For each cutoff k, count how many basis vectors have rank(v) <= k.

Return:
- A list of t integers, one count per cutoff, in the same order as cutoffs.

Limits:
- 0 <= m <= 300, 0 <= n <= 300.
- Each vector has at most 6 ones.
- 0 <= t <= 5, and every cutoff is between 0 and 3.
- A good solution must handle the largest inputs in about a second.

Worked example:
basis = [[1, 0, 0], [0, 1, 0], [1, 1, 0]]
cutoffs = [0, 1, 2]
The three vectors are e1, e2, and e1 xor e2. Each is the xor of the other two, so all ranks are 2.
Return [0, 0, 3].
'''

ENTRY = "sparse_xor_basis_kth_cutoff_batch"

def brute(basis, cutoffs):
    m = len(basis)
    if not cutoffs:
        return []
    max_cutoff = max(cutoffs)
    ranks = []
    for i in range(m):
        v = basis[i]
        others = [j for j in range(m) if j != i]
        max_s = min(max_cutoff, len(others))
        found = None
        for s in range(0, max_s + 1):
            ok = False
            for combo in itertools.combinations(others, s):
                x = [0] * len(v)
                for j in combo:
                    bj = basis[j]
                    for p in range(len(v)):
                        if bj[p]:
                            x[p] ^= 1
                if x == v:
                    ok = True
                    break
            if ok:
                found = s
                break
        ranks.append(found)
    return [sum(1 for r in ranks if r is not None and r <= k) for k in cutoffs]

def gen_small(rng):
    cases = [
        ([], [0, 1, 2]),
        ([[0, 0]], [0, 1, 2]),
        ([[1, 0]], [0, 1, 2]),
        ([[1, 0], [1, 0]], [0, 1, 2]),
        ([[0, 0], [0, 0]], [0, 1]),
        ([[0, 0], [1, 0]], [0, 1, 2]),
        ([[1, 0, 0], [0, 1, 0], [1, 1, 0]], [0, 1, 2]),
        ([[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 1]], [0, 1, 2, 3]),
        ([[1, 1], [1, 1], [0, 0]], [0, 1, 2]),
        ([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [1, 1, 1, 0]], [0, 1, 2, 3]),
        ([[1, 0], [0, 1], [1, 1], [0, 0]], [0, 1, 2]),
        ([[1, 1, 1], [1, 1, 0], [1, 0, 1], [0, 1, 1]], [0, 1, 2, 3]),
    ]
    while len(cases) < 25:
        n = rng.randint(1, 4)
        m = rng.randint(1, 5)
        basis = []
        for _ in range(m):
            w = rng.randint(0, 2)
            vec = [0] * n
            for p in rng.sample(range(n), w):
                vec[p] = 1
            basis.append(vec)
        cutoffs = sorted(rng.sample([0, 1, 2, 3], rng.randint(1, 3)))
        cases.append((basis, cutoffs))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 300
        m = 300
        basis = []
        for _ in range(m):
            w = rng.randint(3, 6)
            vec = [0] * n
            for p in rng.sample(range(n), w):
                vec[p] = 1
            basis.append(vec)
        cutoffs = rng.choice([[0, 1, 2, 3], [1, 2, 3], [0, 2, 3]])
        cases.append((basis, cutoffs))
    return cases
