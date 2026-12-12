SPEC = '''xor_prefix_descent_min_value(x)

Given a list x of n integers, 0 <= n <= 2500 and 0 <= x_i < 2^20, define the prefix XORs p_i = x_1 xor x_2 xor ... xor x_i for i = 1..n. Let f(v) be the number of 1-bits in the binary representation of v (the popcount of v).

A move from index i to index j is legal iff i < j <= n and f(p_j) < f(p_i). Starting at index 1, repeatedly make legal moves. A path is i_0 = 1 < i_1 < ... < i_k. Its hop count is k, and its total descent is sum_{t=1..k} (f(p_{i_{t-1}}) - f(p_{i_t})).

Among all paths starting at index 1, choose those with maximum hop count; among those, choose the one with minimum total descent. Return a tuple (max_hops, min_total_descent) of two integers. If n is 0 or 1, return (0, 0).

The solution must handle n = 2500 in about a second.

Worked example: x = [3, 2, 1]. Then p = [3, 1, 0], f(p) = [2, 1, 0]. The path 1 -> 2 -> 3 is legal, has 2 hops, and total descent (2 - 1) + (1 - 0) = 2. Return (2, 2).'''

ENTRY = "xor_prefix_descent_min_value"

def brute(x):
    p = []
    acc = 0
    for v in x:
        acc ^= v
        p.append(acc)
    n = len(p)
    if n == 0:
        return (0, 0)

    best_hops = -1
    best_desc = None

    def rec(i, hops, desc):
        nonlocal best_hops, best_desc
        if hops > best_hops or (hops == best_hops and (best_desc is None or desc < best_desc)):
            best_hops = hops
            best_desc = desc
        fi = bin(p[i]).count("1")
        for j in range(i + 1, n):
            fj = bin(p[j]).count("1")
            if fj < fi:
                rec(j, hops + 1, desc + (fi - fj))

    rec(0, 0, 0)
    return (best_hops, best_desc)

def gen_small(rng):
    cases = [
        [],
        [0],
        [1],
        [3, 2, 1],
        [1, 2, 3],
        [5, 3, 6, 9, 12, 5],
        [7, 7, 7],
        [0, 0, 0, 0],
        [2 ** 19, 2 ** 19, 1],
        [15, 10, 5, 0],
        [8, 4, 2, 1],
        [0, 1, 2, 3, 4, 5],
        [255, 170, 85, 42, 21],
        [1, 1, 1, 1, 1],
        [2 ** 20 - 1, 2 ** 20 - 1, 2 ** 20 - 1],
        [9, 6, 3, 0],
        [4, 2, 1, 0],
        [12, 8, 4, 2, 1],
        [1, 3, 2, 0],
        [2, 1, 0],
        [6, 3, 1],
        [10, 5, 2, 1],
        [14, 7, 3, 1],
        [11, 13, 7, 5],
        [0, 5, 10, 15, 20],
    ]
    for _ in range(20):
        length = rng.randrange(0, 7)
        cases.append([rng.randrange(0, 16) for _ in range(length)])
    return [(list(case),) for case in cases]

def gen_large(rng):
    cases = []
    for _ in range(3):
        cases.append([rng.randrange(0, 2 ** 20) for _ in range(2500)])
    return [(case,) for case in cases]
