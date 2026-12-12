import random
import math
import itertools
import collections
import string
import re
import fractions
import functools
import heapq
import bisect

SPEC = '''
xor_basis_min_generated_weight_count(vectors, targets)

You are given a list `vectors` of nonnegative integer bitmasks over GF(2). Each vector is a basis element; its index is its label. You are also given a list `targets` of nonnegative integer bitmasks.

For each target, consider all subsets of the basis vectors. The xor of a subset is the bitwise xor of the selected vectors. The weight of a subset is the number of selected basis vectors. Find the minimum weight among all subsets whose xor equals the target. Count how many subsets attain that minimum weight.

Return a list of integers, one per target, giving that count. If no subset has xor equal to a target, return 0 for that target. The empty subset has xor 0 and weight 0.

Rules:
- Each basis vector may be used at most once.
- Duplicate vectors are distinct basis elements and are counted separately by index.
- Vectors and targets are nonnegative integers with at most 22 bits.
- `vectors` has at most 40 elements; `targets` has at most 20 elements.
- The solution must handle the largest allowed inputs in about a second.

Worked example:
vectors = [1, 2, 3]
targets = [3, 0, 1]
Returns [1, 1, 1].
Reason: for target 3, the minimum weight is 1 via {3}; for target 0, the minimum weight is 0 via the empty subset; for target 1, the minimum weight is 1 via {1}.
'''

ENTRY = "xor_basis_min_generated_weight_count"

def brute(vectors, targets):
    n = len(vectors)
    out = []
    for target in targets:
        best = None
        count = 0
        for mask in range(1 << n):
            xor = 0
            weight = 0
            for i in range(n):
                if (mask >> i) & 1:
                    xor ^= vectors[i]
                    weight += 1
            if xor == target:
                if best is None or weight < best:
                    best = weight
                    count = 1
                elif weight == best:
                    count += 1
        out.append(0 if best is None else count)
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([], [0, 1, 3]),
        ([0], [0, 1]),
        ([5], [5, 0, 7]),
        ([1, 2, 3], [3, 0, 1]),
        ([1, 1, 2], [1, 2, 0]),
        ([1, 2, 3], [1, 2, 3, 0]),
        ([4, 5, 1], [0, 4, 5, 1]),
        ([0, 0, 0], [0, 1]),
        ([7, 6, 5, 4], [3, 7, 0]),
    ]
    for _ in range(18):
        dim = rng.choice([1, 2, 3, 4])
        n = rng.randint(0, 5)
        vectors = [rng.getrandbits(dim) for _ in range(n)]
        targets = [rng.getrandbits(dim) for _ in range(rng.randint(0, 4))]
        cases.append((vectors, targets))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        dim = 22
        n = 40
        m = 20
        vectors = [rng.getrandbits(dim) for _ in range(n)]
        targets = [rng.getrandbits(dim) for _ in range(m)]
        cases.append((vectors, targets))
    return cases
