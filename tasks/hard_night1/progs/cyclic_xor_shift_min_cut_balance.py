import random

SPEC = '''
Given a list `a` of nonnegative integers, treat it as a cyclic array. For every cyclic shift of `a`, the xor of the shifted list is the same reference value T. For a cut point k (0 <= k < len(a)), let P_k be the xor of the first k elements of `a`; the xor of the remaining elements is T xor P_k. The imbalance of cut k is abs(P_k - (T xor P_k)). Return the smallest cut point k whose imbalance is minimal. If `a` is empty, return -1. Ties are broken by returning the smaller cut point.

Function signature: cyclic_xor_shift_min_cut_balance(a)

Input limits: 0 <= len(a) <= 150000; each element is an integer in [0, 2**32 - 1]. The solution must handle the largest inputs in about one second.

Worked example: cyclic_xor_shift_min_cut_balance([1, 2, 4]) == 2. The common shift xor is 7; cut imbalances are k=0: 7, k=1: 5, k=2: 1.
'''

ENTRY = "cyclic_xor_shift_min_cut_balance"

def brute(a):
    if not a:
        return -1
    n = len(a)
    t = 0
    for x in a:
        t ^= x
    best_k = None
    best_imb = None
    for k in range(n):
        p = 0
        for x in a[:k]:
            p ^= x
        q = t ^ p
        imb = abs(p - q)
        if best_imb is None or imb < best_imb:
            best_imb = imb
            best_k = k
    return best_k

def gen_small(rng):
    cases = [
        [],
        [0],
        [1],
        [5],
        [1, 2],
        [3, 3],
        [7, 7, 7],
        [0, 0, 0],
        [1, 2, 3, 4],
        [9, 9, 9, 9],
        [1, 2, 4],
        [5, 5, 1],
        [2, 3, 4, 5],
        [10, 20, 30, 40],
        [1, 1, 2, 2, 3, 3],
        [4, 4, 4, 1],
        [8, 8, 8, 8, 8],
        [2, 2, 2, 2, 2, 2],
        [6, 1, 6, 1],
        [3, 1, 4, 1, 5],
        [7, 7, 1, 1, 1],
        [0, 1, 0, 1],
        [2, 2, 1],
        [5, 1, 5, 1],
        [9, 8, 7, 6, 5],
    ]
    while len(cases) < 30:
        n = rng.randint(0, 7)
        cases.append([rng.randint(0, 15) for _ in range(n)])
    return [(list(c),) for c in cases]

def gen_large(rng):
    n = 150000
    return [
        ([0] * n,),
        ([0 if i % 2 == 0 else 2**32 - 1 for i in range(n)],),
        ([rng.randint(0, 2**32 - 1) for _ in range(n)],),
    ]
