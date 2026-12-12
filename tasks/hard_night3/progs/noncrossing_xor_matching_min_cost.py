import random

SPEC = '''
noncrossing_xor_matching_min_cost(weights)

Given a list of n nonnegative integer weights, find a perfect matching of the n items into unordered pairs that is noncrossing and minimizes total xor-cost.

Definitions:
- Pair cost of (i, j) is weights[i] XOR weights[j].
- Total cost of a matching is the sum of pair costs.
- For pairs (i, j) and (k, l), with i < j and k < l, they cross iff i < k < j < l. A matching is noncrossing iff no two pairs cross.
- Return the minimum total cost as an integer.
- If n is odd, return None. If n is even, return the minimum total cost.

Constraints:
- 0 <= n <= 256.
- Each weight is a nonnegative integer less than 2**31.
- The solution must handle the largest inputs in about one second.

Worked example:
noncrossing_xor_matching_min_cost([1, 2, 3, 4]) == 6
because the noncrossing pairing (0, 3) and (1, 2) has cost (1 XOR 4) + (2 XOR 3) = 5 + 1 = 6.
'''

ENTRY = "noncrossing_xor_matching_min_cost"

def brute(weights):
    n = len(weights)
    if n % 2 == 1:
        return None
    if n == 0:
        return 0

    used = [False] * n
    pairs = []
    best = None

    def rec():
        nonlocal best
        i = None
        for idx in range(n):
            if not used[idx]:
                i = idx
                break
        if i is None:
            ok = True
            for p in range(len(pairs)):
                a, b = pairs[p]
                for q in range(p + 1, len(pairs)):
                    c, d = pairs[q]
                    if a < c < b < d:
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                return
            cost = 0
            for a, b in pairs:
                cost += weights[a] ^ weights[b]
            if best is None or cost < best:
                best = cost
            return

        for j in range(i + 1, n):
            if used[j]:
                continue
            used[i] = True
            used[j] = True
            pairs.append((i, j))
            rec()
            pairs.pop()
            used[j] = False
            used[i] = False

    rec()
    return best

def gen_small(rng):
    cases = [
        [],
        [5],
        [1, 2],
        [0, 0],
        [7, 7],
        [2**31 - 1, 2**31 - 1],
        [1, 2, 3, 4],
        [3, 1, 4, 1, 5, 9],
        [9, 9, 8, 8, 7, 7],
        [1, 2, 3, 4, 5, 6],
        [2, 4, 6, 8, 10, 12],
        [5, 5, 1, 1, 2, 2, 3, 3],
    ]
    while len(cases) < 30:
        n = rng.choice([0, 2, 4, 6, 8, 10])
        cases.append([rng.randint(0, 15) for _ in range(n)])
    for n in [1, 3, 5]:
        cases.append([rng.randint(0, 9) for _ in range(n)])
    return [(w,) for w in cases]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 256
        w = [rng.randint(0, 2**31 - 1) for _ in range(n)]
        cases.append((w,))
    return cases
