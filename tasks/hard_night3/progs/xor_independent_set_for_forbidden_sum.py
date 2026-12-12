import itertools
import random

SPEC = '''
xor_independent_set_for_forbidden_sum(weights, z)

You are given a list `weights` of n nonnegative integers and a nonnegative integer `z`.
Choose a subset of indices I from range(n). The chosen weights are weights[i] for i in I.
The chosen set is valid iff for every unordered pair of distinct chosen indices i and j,
weights[i] XOR weights[j] != z.

Return a list of 0-based indices, sorted ascending, of maximum possible cardinality.
Any maximum-cardinality index list is accepted. If multiple maximum lists exist, any one is correct.

Input limits:
- 0 <= n <= 200000.
- 0 <= weights[i] <= 2^31 - 1 and 0 <= z <= 2^31 - 1.
- The solution must handle the largest inputs in about one second.

Worked example:
weights = [1, 2, 3, 4]
z = 3
A valid maximum choice is indices [0, 2, 3], i.e. weights [1, 3, 4], because
1 XOR 3 = 2, 1 XOR 4 = 5, and 3 XOR 4 = 7, none equal to 3.
The indices [0, 1] cannot both be chosen because 1 XOR 2 = 3.
Return [0, 2, 3].
'''

ENTRY = "xor_independent_set_for_forbidden_sum"


def brute(weights, z):
    n = len(weights)
    for size in range(0, n + 1):
        for idxs in itertools.combinations(range(n), size):
            ok = True
            for a in range(len(idxs)):
                wa = weights[idxs[a]]
                for b in range(a + 1, len(idxs)):
                    if (wa ^ weights[idxs[b]]) == z:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                return list(idxs)
    return []


def gen_small(rng):
    cases = [
        ([], 0),
        ([], 5),
        ([7], 3),
        ([5, 5, 5], 0),
        ([5, 5, 5], 1),
        ([1, 2], 3),
        ([1, 2, 3, 4], 3),
        ([0, 3], 3),
        ([0, 0, 3], 3),
        ([1, 2, 3], 3),
        ([4, 7], 3),
        ([8, 9], 1),
        ([8, 9, 10], 1),
        ([0, 1, 2, 3], 3),
        ([0, 1, 2, 3], 1),
        ([15, 0], 15),
        ([2**31 - 1, 2**31 - 1], 0),
        ([2**31 - 1, 0], 2**31 - 1),
        ([6, 3, 5], 5),
        ([1, 3, 2], 1),
        ([9, 7, 8], 15),
        ([10, 12, 6], 14),
        ([0, 2, 4, 6], 2),
        ([1, 3, 5, 7], 2),
        ([2, 3, 1], 3),
        ([4, 5, 6, 7], 1),
        ([8, 10, 12], 2),
        ([0, 4, 8, 12], 4),
    ]
    for _ in range(6):
        n = rng.randint(0, 8)
        weights = [rng.randint(0, 15) for _ in range(n)]
        z = rng.randint(0, 15)
        cases.append((weights, z))
    return cases


def gen_large(rng):
    n = 200000
    weights = [rng.randint(0, 2**31 - 1) for _ in range(n)]
    z = rng.randint(0, 2**31 - 1)
    cases = [(weights, z)]

    weights = [rng.choice([0, 1, 2, 3]) for _ in range(n)]
    cases.append((weights, 3))

    weights = [rng.randint(0, 2**31 - 1) for _ in range(n)]
    cases.append((weights, 0))

    return cases
