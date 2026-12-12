SPEC = '''
signed_arc_cover_xor_packing(k, required_count_parity, required_sign_xor, arcs)

There are k colors, indexed 0 through k-1. Each arc is a tuple (cost, mask, sign):
- cost is an integer, between -100 and 100 inclusive.
- mask is a nonzero integer bitmask with bit j set exactly when the arc covers color j.
- sign is 0 or 1.

required_count_parity and required_sign_xor are lists of k bits.

Choose a subset of arcs minimizing the sum of their costs. For every color j:
- at least one chosen arc covers j;
- the number of chosen arcs covering j has parity equal to required_count_parity[j];
- the xor of the signs of chosen arcs covering j equals required_sign_xor[j].

Return the minimum possible total cost as an integer, or -1 if no subset satisfies all constraints.

Limits: 1 <= k <= 7, 0 <= len(arcs) <= 30. The solution must handle the largest allowed inputs in about one second.

Worked example:
signed_arc_cover_xor_packing(2, [1, 1], [0, 0], [(5, 3, 0), (3, 1, 1), (4, 2, 1)])
returns 5: choose only the first arc, which covers both colors once with sign xor 0 and costs 5.
'''

ENTRY = "signed_arc_cover_xor_packing"


def brute(k, required_count_parity, required_sign_xor, arcs):
    m = len(arcs)
    best = None
    for mask in range(0, 1 << m):
        cnt_parity = [0] * k
        sign_xor = [0] * k
        covered = [False] * k
        cost = 0
        for i in range(m):
            if (mask >> i) & 1:
                c, amask, sign = arcs[i]
                cost += c
                for j in range(k):
                    if (amask >> j) & 1:
                        cnt_parity[j] ^= 1
                        sign_xor[j] ^= sign
                        covered[j] = True
        ok = True
        for j in range(k):
            if not covered[j]:
                ok = False
                break
            if cnt_parity[j] != required_count_parity[j]:
                ok = False
                break
            if sign_xor[j] != required_sign_xor[j]:
                ok = False
                break
        if ok and (best is None or cost < best):
            best = cost
    return -1 if best is None else best


def gen_small(rng):
    cases = [
        (1, [1], [0], []),
        (1, [1], [0], [(0, 1, 0)]),
        (1, [0], [0], [(5, 1, 0), (5, 1, 0)]),
        (1, [1], [0], [(2, 1, 0), (2, 1, 0)]),
        (1, [1], [1], [(1, 1, 0), (1, 1, 1)]),
        (1, [1], [0], [(-5, 1, 0)]),
        (2, [1, 1], [0, 0], [(5, 3, 0), (3, 1, 1), (4, 2, 1)]),
        (2, [1, 1], [1, 1], [(3, 1, 1), (4, 2, 1)]),
        (2, [0, 0], [0, 0], [(1, 3, 0), (1, 3, 0)]),
        (2, [1, 0], [0, 0], [(2, 3, 0), (9, 1, 0)]),
        (3, [1, 1, 1], [0, 0, 0], [(10, 7, 0)]),
        (3, [1, 1, 1], [0, 0, 0], [(1, 1, 0), (1, 2, 0), (1, 4, 0)]),
        (3, [1, 1, 1], [0, 0, 0], [(1, 1, 1), (1, 2, 1), (1, 4, 1)]),
        (2, [1, 1], [0, 0], [(1, 3, 1), (1, 3, 1)]),
        (4, [1, 1, 1, 1], [0, 0, 0, 0], [(7, 15, 0)]),
        (1, [1], [0], [(0, 1, 1)]),
    ]
    for _ in range(24):
        k = rng.randint(1, 3)
        m = rng.randint(0, 5)
        arcs = []
        for _ in range(m):
            amask = rng.randint(1, (1 << k) - 1)
            arcs.append((rng.randint(-5, 5), amask, rng.randint(0, 1)))
        req_count = [rng.randint(0, 1) for _ in range(k)]
        req_sign = [rng.randint(0, 1) for _ in range(k)]
        cases.append((k, req_count, req_sign, arcs))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        k = 7
        m = 30
        arcs = []
        for _ in range(m):
            amask = rng.randint(1, (1 << k) - 1)
            arcs.append((rng.randint(-20, 20), amask, rng.randint(0, 1)))
        req_count = [rng.randint(0, 1) for _ in range(k)]
        req_sign = [rng.randint(0, 1) for _ in range(k)]
        cases.append((k, req_count, req_sign, arcs))
    return cases
