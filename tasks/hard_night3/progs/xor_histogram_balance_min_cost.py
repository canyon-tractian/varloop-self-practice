SPEC = '''
xor_histogram_balance_min_cost(a, w, t0, t1)

Given a list a of n binary values (0/1), a sliding window length w (always 2), and target counts t0 and t1 for xor classes of adjacent-pair windows, compute the minimum number of bits in a that must be flipped so that exactly t0 of the n-1 adjacent-pair windows have xor class 0 and exactly t1 have xor class 1.

For adjacent pair (a[i], a[i+1]), the xor class is a[i] xor a[i+1]. After flipping a subset of bits, the class of pair i is (a[i] xor x[i]) xor (a[i+1] xor x[i+1]), where x[i] is 1 if bit i is flipped.

Return the minimum number of flipped bits, or -1 if the instance is impossible (n < 2, w != 2, t0 or t1 < 0, or t0 + t1 != n - 1).

Input size limits: 2 <= n <= 3000, w = 2, 0 <= t0,t1, t0 + t1 = n - 1. The solution must handle the largest sizes in about a second.

Worked example: xor_histogram_balance_min_cost([0, 1, 1, 0], 2, 2, 1) returns 1. The adjacent-pair classes before flipping are [1, 0, 1]; flipping the first bit gives classes [0, 0, 1], with one class-1 window and two class-0 windows.
'''

ENTRY = "xor_histogram_balance_min_cost"

def brute(a, w, t0, t1):
    n = len(a)
    if n < 2 or w != 2:
        return -1
    m = n - 1
    if t0 < 0 or t1 < 0 or t0 + t1 != m:
        return -1
    best = None
    for mask in range(1 << n):
        flips = mask.bit_count()
        if best is not None and flips >= best:
            continue
        ones = 0
        for j in range(m):
            x0 = a[j] ^ ((mask >> j) & 1)
            x1 = a[j + 1] ^ ((mask >> (j + 1)) & 1)
            ones += x0 ^ x1
        zeros = m - ones
        if zeros == t0 and ones == t1:
            if best is None or flips < best:
                best = flips
    return best if best is not None else -1

def gen_small(rng):
    cases = [
        ([0, 1], 2, 0, 1),
        ([0, 1], 2, 1, 0),
        ([1, 1], 2, 1, 0),
        ([1, 1], 2, 0, 1),
        ([0, 0, 0], 2, 2, 0),
        ([0, 0, 0], 2, 0, 2),
        ([1, 0, 1], 2, 1, 1),
        ([1, 0, 1], 2, 2, 0),
        ([1, 0, 1], 2, 0, 2),
        ([0, 1, 0, 1], 2, 2, 1),
        ([0, 1, 0, 1], 2, 1, 2),
        ([1, 1, 0, 0], 2, 1, 2),
    ]
    while len(cases) < 30:
        n = rng.randint(2, 8)
        a = [rng.randint(0, 1) for _ in range(n)]
        m = n - 1
        t1 = rng.randint(0, m)
        t0 = m - t1
        cases.append((a, 2, t0, t1))
    return cases

def gen_large(rng):
    cases = []
    for i in range(3):
        n = 3000
        a = [rng.randint(0, 1) for _ in range(n)]
        m = n - 1
        if i == 0:
            t1 = 1500
        elif i == 1:
            t1 = 1499
        else:
            t1 = 1500
        t0 = m - t1
        cases.append((a, 2, t0, t1))
    return cases
