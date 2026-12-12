SPEC = '''
minimum_xor_basis_target_match(target: int, vectors: list[tuple[int, int]]) -> int | None

Choose a subset of the given vectors, using each vector at most once, whose xor equals `target`. Return the minimum possible sum of the chosen vectors' costs as an integer. Return `None` if no subset has xor equal to `target`.

Rules:
- `target` and every vector value are 16-bit unsigned integers, from 0 to 65535 inclusive.
- `vectors` is a list of `(vector, cost)` tuples. Costs are nonnegative integers up to 10^9.
- The empty subset is allowed and has xor 0 and cost 0.
- Each vector may be used at most once.
- `len(vectors)` may be up to 300. The largest tests must be handled in about one second in total.

Worked example:
`minimum_xor_basis_target_match(5, [(1, 10), (4, 7), (5, 100)])` returns `17`, because vectors `1` and `4` xor to `5` and cost `10 + 7 = 17`.
'''

ENTRY = "minimum_xor_basis_target_match"

def brute(target, vectors):
    best = None
    n = len(vectors)
    for mask in range(1 << n):
        cur = 0
        cost = 0
        for i in range(n):
            if (mask >> i) & 1:
                cur ^= vectors[i][0]
                cost += vectors[i][1]
        if cur == target:
            if best is None or cost < best:
                best = cost
    return best

def gen_small(rng):
    cases = [
        (0, []),
        (1, []),
        (5, [(5, 9)]),
        (5, [(1, 4)]),
        (5, [(1, 4), (4, 7)]),
        (0, [(3, 100)]),
        (0, [(0, 5)]),
        (7, [(1, 1), (2, 2), (4, 3)]),
        (7, [(1, 100), (2, 100), (4, 100), (7, 1)]),
        (15, [(8, 1), (8, 2)]),
        (6, [(2, 5), (4, 5), (6, 1)]),
        (6, [(2, 5), (4, 5)]),
        (3, [(1, 2), (2, 3), (3, 100)]),
        (3, [(1, 2), (2, 3), (1, 4)]),
        (5, [(1, 10), (4, 7), (5, 100)]),
        (5, [(1, 10), (4, 7), (5, 100), (5, 1)]),
        (10, [(8, 1), (2, 1), (10, 100)]),
        (10, [(8, 1), (2, 1), (8, 100), (2, 100)]),
        (9, [(8, 1), (1, 1), (9, 100)]),
        (9, [(8, 5), (1, 5), (9, 1)]),
        (12, [(8, 1), (4, 1), (12, 100)]),
        (12, [(8, 2), (4, 2), (12, 3)]),
        (5, [(1, 3), (4, 3), (5, 6)]),
        (0, [(7, 1), (7, 2)]),
        (255, [(255, 1)]),
        (255, [(1, 1), (2, 1), (4, 1), (8, 1), (16, 1), (32, 1), (64, 1), (128, 1)]),
        (255, [(1, 100), (2, 100), (4, 100), (8, 100), (16, 100), (32, 100), (64, 100), (128, 100), (255, 1)]),
        (0, [(0, 0)]),
        (1, [(2, 1)]),
        (2, [(1, 1)]),
    ]
    for _ in range(12):
        n = rng.randint(0, 6)
        target = rng.randint(0, 15)
        vectors = [(rng.randint(0, 15), rng.randint(0, 20)) for _ in range(n)]
        cases.append((target, vectors))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 300
        target = rng.randint(0, 65535)
        vectors = [(rng.randint(0, 65535), rng.randint(1, 10 ** 9)) for _ in range(n)]
        cases.append((target, vectors))
    return cases
