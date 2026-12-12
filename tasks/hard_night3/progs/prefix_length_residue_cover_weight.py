SPEC = '''
prefix_length_residue_cover_weight(a, m, targets, weights)

Input:
- a: list of positive integers, each a_i = 2^e_i for integer e_i >= 0.
- m: a power of two, m = 2^k for integer k >= 1.
- targets: list of residues t in [0, m). Every target is either 0 or a power of two modulo m, i.e. t = 2^j for some 0 <= j < k. Targets may contain duplicates.
- weights: list of nonnegative integers, length len(a).

For each prefix i = 1..n, let L_i = lcm(a_1, ..., a_i) and r_i = L_i mod m.
Choose a subset S of prefix indices that minimizes sum(weights[i-1] for i in S) such that for every target t in targets, at least one chosen prefix i has r_i = t.
Return the minimum total weight as an int, or -1 if some target cannot occur as r_i for any prefix.

Input size limits:
- n <= 200000.
- k <= 20, so m <= 2^20.
- e_i <= k + 2.
- weights <= 10^9.
- The solution must handle the largest sizes in about one second.

Worked example:
a = [1, 2, 4, 8], m = 8, targets = [1, 2, 4, 0], weights = [1, 2, 3, 4].
Prefix lcms are 1, 2, 4, 8, whose residues mod 8 are 1, 2, 4, 0.
Choosing prefixes 1, 2, 3, 4 costs 1 + 2 + 3 + 4 = 10.
Return 10.
'''

ENTRY = "prefix_length_residue_cover_weight"

def brute(a, m, targets, weights):
    n = len(a)
    k = m.bit_length() - 1
    r_list = []
    cur_exp = -1
    for x in a:
        e = x.bit_length() - 1
        if e > cur_exp:
            cur_exp = e
        r_list.append(0 if cur_exp >= k else (1 << cur_exp))

    target_set = set(targets)
    if not target_set:
        return 0

    best = None
    for mask in range(1, 1 << n):
        covered = set()
        cost = 0
        for i in range(n):
            if (mask >> i) & 1:
                covered.add(r_list[i])
                cost += weights[i]
        if target_set <= covered:
            if best is None or cost < best:
                best = cost
    return best if best is not None else -1

def gen_small(rng):
    tuples = []
    tuples.append(([], 2, [], []))
    tuples.append(([], 4, [0], []))
    tuples.append(([1], 2, [1], [5]))
    tuples.append(([1], 2, [0], [5]))
    tuples.append(([2], 4, [2], [3]))
    tuples.append(([4], 4, [0], [7]))
    tuples.append(([2, 2], 4, [2], [1, 2]))
    tuples.append(([1, 2, 4], 8, [1, 2, 4], [9, 8, 7]))
    tuples.append(([1, 2, 4], 8, [0], [9, 8, 7]))
    tuples.append(([8, 1], 4, [0], [3, 4]))
    tuples.append(([2, 8], 4, [2, 0], [5, 6]))
    tuples.append(([1, 1, 1], 2, [1], [0, 0, 0]))
    tuples.append(([2, 2, 2], 2, [0], [1, 1, 1]))
    tuples.append(([1, 2], 8, [1, 2, 4], [1, 1]))
    tuples.append(([1, 2, 4, 8], 8, [1, 2, 4, 0], [1, 2, 3, 4]))
    tuples.append(([1, 2], 4, [1, 1], [3, 4]))

    while len(tuples) < 30:
        k = rng.choice([1, 2, 3])
        m = 1 << k
        n = rng.randint(0, 7)
        a = [1 << rng.randint(0, k + 1) for _ in range(n)]
        weights = [rng.randint(0, 5) for _ in range(n)]
        valid = [0] + [1 << j for j in range(k)]
        targets = [t for t in valid if rng.random() < 0.5]
        tuples.append((a, m, targets, weights))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        k = rng.choice([12, 16, 20])
        m = 1 << k
        n = 200000
        a = [1 << rng.randint(0, k + 2) for _ in range(n)]
        weights = [rng.randint(0, 10 ** 9) for _ in range(n)]
        valid = [0] + [1 << j for j in range(k)]
        targets = [t for t in valid if rng.random() < 0.5]
        if not targets:
            targets = [valid[0]]
        tuples.append((a, m, targets, weights))
    return tuples
