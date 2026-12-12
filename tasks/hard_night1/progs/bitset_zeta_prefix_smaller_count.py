SPEC = '''
bitset_zeta_prefix_smaller_count(positions, k, limit)

Given a list `positions` of distinct 0-based bit indices, a nonnegative integer `k`, and a nonnegative integer `limit`, count how many integers `x` with `0 <= x < limit` satisfy the following condition.

Let `L = max(positions) + 1` if `positions` is nonempty, otherwise `L = 0`. Let `y` be the integer whose set bits are exactly `positions` (`y = sum(1 << p for p in positions)`), and let `mask = (1 << L) - 1` (`mask = 0` when `L = 0`). For each `x`, let `x_prefix = x & mask` (the `L` least significant bits of `x`; `0` when `L = 0`) and `y_prefix = y`. Compute `z = x_prefix XOR y_prefix`. The condition is `popcount(z) <= k`, where `popcount(z)` is the number of set bits of `z`.

Return the count as an integer.

Constraints: `positions` contains at most 60 distinct integers, each between 0 and 59 inclusive. `k` is between 0 and 60 inclusive. `limit` is between 0 and 1_000_000_000 inclusive. The solution must handle the largest sizes in about one second.

Worked example: `bitset_zeta_prefix_smaller_count([0, 2], 1, 8)` returns `4`. Here `L = 3`, `y = 5`, `mask = 7`; among `x = 0..7`, the values `x = 1, 4, 5, 7` give `popcount((x & 7) XOR 5) <= 1`, so the answer is `4`.
'''

ENTRY = "bitset_zeta_prefix_smaller_count"


def brute(positions, k, limit):
    L = max(positions) + 1 if positions else 0
    y = 0
    for p in positions:
        y |= 1 << p
    mask = (1 << L) - 1
    answer = 0
    for x in range(limit):
        z = ((x & mask) ^ y)
        if z.bit_count() <= k:
            answer += 1
    return answer


def gen_small(rng):
    tuples = [
        ([], 0, 0),
        ([], 0, 1),
        ([], 0, 5),
        ([], 2, 7),
        ([0], 0, 0),
        ([0], 0, 1),
        ([0], 0, 2),
        ([0], 0, 3),
        ([0], 0, 4),
        ([0], 0, 5),
        ([0], 1, 4),
        ([0], 2, 4),
        ([0], 5, 3),
        ([1], 0, 4),
        ([1], 1, 4),
        ([2], 0, 8),
        ([2], 1, 8),
        ([2], 2, 8),
        ([0, 2], 1, 8),
        ([0, 2], 0, 8),
        ([0, 2], 2, 8),
        ([0, 2], 3, 8),
        ([0, 1, 2], 1, 8),
        ([0, 1, 2], 3, 8),
        ([0, 1, 2], 4, 8),
        ([3], 0, 16),
        ([3], 1, 16),
        ([1, 3], 1, 16),
        ([0, 1, 2, 3], 2, 16),
        ([0, 1, 2, 3], 4, 16),
        ([0, 1, 2, 3], 5, 16),
    ]
    for _ in range(25):
        L = rng.randint(0, 4)
        positions = sorted(rng.sample(range(L), rng.randint(0, L))) if L else []
        k = rng.randint(0, L + 1)
        limit = rng.randint(0, (1 << L) + 2)
        tuples.append((positions, k, limit))
    return tuples


def gen_large(rng):
    tuples = []
    for i in range(3):
        if i == 0:
            positions = [0, 59]
            k = 0
        elif i == 1:
            positions = list(range(0, 60, 2))
            k = 30
        else:
            positions = sorted(rng.sample(range(60), 25))
            k = rng.randint(0, 60)
        limit = rng.randint(950_000_000, 1_000_000_000)
        tuples.append((positions, k, limit))
    return tuples
