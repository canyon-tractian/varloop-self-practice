SPEC = '''
noncrossing_matching_xor_path_weight_min(weights)

Given a list `weights` of integers, consider all perfect matchings of the indices 0..n-1, where n = len(weights).

Rules:
- If n is odd, return None.
- If n == 0, return 0.
- Otherwise n is even and 2 <= n <= 200. Each weight is an integer in [0, 2**32 - 1].
- The cost of matching indices i < j is the XOR of weights[i], weights[i+1], ..., weights[j].
- The total cost of a matching is the sum of the pair costs.
- A matching is noncrossing if, for any two pairs (i, j) and (k, l), with i < j and k < l, it is not the case that i < k < j < l or k < i < l < j.
- Return the minimum total cost over all noncrossing perfect matchings.

Worked example:
weights = [1, 2, 3, 4]
The noncrossing matching pairs (0, 3) and (1, 2).
Cost of (0, 3) = 1 ^ 2 ^ 3 ^ 4 = 4.
Cost of (1, 2) = 2 ^ 3 = 1.
Total = 4 + 1 = 5.
Return 5.
'''

ENTRY = "noncrossing_matching_xor_path_weight_min"

def brute(weights):
    n = len(weights)
    if n % 2 == 1:
        return None
    if n == 0:
        return 0

    best = None

    def pair_cost(i, j):
        x = 0
        for t in range(i, j + 1):
            x ^= weights[t]
        return x

    def crossing(pairs):
        for a in range(len(pairs)):
            i, j = pairs[a]
            for b in range(a + 1, len(pairs)):
                k, l = pairs[b]
                if (i < k < j < l) or (k < i < l < j):
                    return True
        return False

    def rec(remaining, pairs):
        nonlocal best
        if not remaining:
            if crossing(pairs):
                return
            total = 0
            for i, j in pairs:
                total += pair_cost(i, j)
            if best is None or total < best:
                best = total
            return
        i = remaining[0]
        for idx in range(1, len(remaining)):
            j = remaining[idx]
            new_remaining = remaining[1:idx] + remaining[idx + 1:]
            rec(new_remaining, pairs + [(i, j)])

    rec(list(range(n)), [])
    return best

def gen_small(rng):
    tuples = [
        ([],),
        ([7],),
        ([1, 2, 3],),
        ([5, 5],),
        ([0, 0],),
        ([2**32 - 1, 2**32 - 1],),
        ([1, 2, 3, 4],),
        ([1, 2, 3, 4, 5, 6],),
        ([9, 9, 9, 9],),
        ([0, 1, 0, 1],),
        ([3, 1, 4, 1, 5, 9],),
        ([7, 7, 7, 7, 7, 7],),
        ([1, 2, 3, 4, 5, 6, 7, 8],),
        ([0] * 8,),
        ([2**32 - 1] * 8,),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10],),
    ]
    for _ in range(20):
        n = rng.choice([0, 2, 4, 6, 8])
        tuples.append(([rng.randint(0, 15) for _ in range(n)],))
    return tuples

def gen_large(rng):
    return [
        ([rng.randint(0, 255) for _ in range(200)],),
        ([0 if i % 2 == 0 else 2**32 - 1 for i in range(200)],),
        ([rng.randint(0, 2**32 - 1) for _ in range(200)],),
    ]
