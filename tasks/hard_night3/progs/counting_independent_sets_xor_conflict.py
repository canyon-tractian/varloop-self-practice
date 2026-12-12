import random

SPEC = '''
counting_independent_sets_xor_conflict(labels, modulus, target_residue)

You are given n elements with xor labels. Two elements conflict iff the absolute difference of their labels is at most 1. An independent set is a subset of indices with no conflicting pair. The xor value of a subset is the xor of the labels of its chosen elements.

Return the number of independent subsets, including the empty subset, whose xor value modulo modulus equals target_residue.

Rules:
- labels is a list of n nonnegative integers.
- 0 <= n <= 2000.
- 0 <= labels[i] <= 10**9.
- 1 <= modulus <= 16.
- 0 <= target_residue < modulus.
- The empty subset is independent and has xor value 0.
- Return a Python integer.
- The solution must handle the largest sizes in about a second.

Worked example:
counting_independent_sets_xor_conflict([1, 2, 4], 2, 0) == 4
'''

ENTRY = "counting_independent_sets_xor_conflict"

def brute(labels, modulus, target_residue):
    n = len(labels)
    total = 0
    for mask in range(1 << n):
        chosen = [i for i in range(n) if ((mask >> i) & 1)]
        ok = True
        for ii in range(len(chosen)):
            for jj in range(ii + 1, len(chosen)):
                if abs(labels[chosen[ii]] - labels[chosen[jj]]) <= 1:
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            continue
        x = 0
        for i in chosen:
            x ^= labels[i]
        if x % modulus == target_residue:
            total += 1
    return total

def gen_small(rng):
    tuples = [
        ([], 1, 0),
        ([], 16, 15),
        ([0], 1, 0),
        ([0], 2, 1),
        ([7], 3, 1),
        ([1, 2], 2, 0),
        ([1, 2, 3], 2, 0),
        ([0, 2], 2, 0),
        ([0, 1, 2, 3], 4, 0),
        ([10**9, 10**9 + 1], 2, 0),
        ([10**9, 10**9 + 2], 2, 0),
        ([10**9, 10**9 + 1, 10**9 + 2], 2, 0),
        ([5, 5, 5], 3, 2),
        ([0, 0, 1], 2, 0),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 6)
        labels = [rng.randint(0, 5) for _ in range(n)]
        modulus = rng.randint(1, 4)
        target = rng.randint(0, modulus - 1)
        tuples.append((labels, modulus, target))
    return tuples

def gen_large(rng):
    out = []
    for _ in range(3):
        labels = [rng.randint(0, 10**9) for _ in range(2000)]
        modulus = 16
        target = rng.randint(0, modulus - 1)
        out.append((labels, modulus, target))
    return out
