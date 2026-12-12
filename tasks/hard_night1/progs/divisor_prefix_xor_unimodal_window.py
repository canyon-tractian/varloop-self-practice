SPEC = '''
divisor_prefix_xor_unimodal_window(a, k, d)

Given an integer array `a`, a window size `k`, and a positive modulus `d`, compute the prefix xor array `p`, where `p[i] = a[0] ^ a[1] ^ ... ^ a[i]`.

For each index `i` from `0` to `len(a) - 1`, let `l = max(0, i - k + 1)` and let `w = [p[l], p[l + 1], ..., p[i]]` be the window ending at `i`.

Between consecutive elements `w[j]` and `w[j + 1]`, call the edge:
- a rise if `w[j] < w[j + 1]`,
- a fall if `w[j] > w[j + 1]`,
- equal otherwise.

The window `w` is unimodal if it does not contain a fall edge followed later by a rise edge, i.e. there do not exist indices `j < m` such that `w[j] > w[j + 1]` and `w[m] < w[m + 1]`. Otherwise the window is non-unimodal.

Return the number of indices `i` such that the window ending at `i` is non-unimodal and `p[i] % d == 0`.

Limits: `0 <= len(a) <= 200000`, `1 <= k <= 5000`, `1 <= d <= 1000000000`, and each `a[i]` is an integer with `0 <= a[i] < 2**31`. The solution must handle the largest sizes in about a second.

Worked example:
`divisor_prefix_xor_unimodal_window([3, 2, 3], 3, 2) == 1`.
Prefix xors are `[3, 1, 2]`. For `i = 2`, the window is `[3, 1, 2]`; it has a fall edge `3 > 1` followed by a rise edge `1 < 2`, so it is non-unimodal, and `p[2] = 2` is divisible by `2`. The other windows are either unimodal or have `p[i] % 2 != 0`.
'''

ENTRY = "divisor_prefix_xor_unimodal_window"

def brute(a, k, d):
    p = []
    cur = 0
    for x in a:
        cur ^= x
        p.append(cur)

    count = 0
    for i in range(len(p)):
        l = max(0, i - k + 1)
        w = p[l:i + 1]

        first_fall = None
        last_rise = None
        for j in range(len(w) - 1):
            x = w[j]
            y = w[j + 1]
            if x > y:
                if first_fall is None:
                    first_fall = j
            elif x < y:
                last_rise = j

        non_unimodal = (
            first_fall is not None
            and last_rise is not None
            and last_rise > first_fall
        )
        if non_unimodal and p[i] % d == 0:
            count += 1
    return count

def gen_small(rng):
    return [
        ([], 1, 1),
        ([0], 1, 1),
        ([5], 1, 2),
        ([5], 1, 5),
        ([0, 0, 0], 2, 3),
        ([1, 2, 3], 2, 2),
        ([3, 2, 3], 3, 2),
        ([1, 2, 1], 2, 2),
        ([2, 1, 2], 2, 2),
        ([1, 1, 1], 3, 1),
        ([7, 7, 7, 7], 4, 7),
        ([1, 2, 3, 4, 5], 5, 3),
        ([9, 8, 7, 6, 5], 3, 2),
        ([0, 1, 2, 3, 4, 5, 6, 7], 4, 5),
        ([2**31 - 1, 2**31 - 1], 2, 2),
        ([2**31 - 1, 0], 1, 2**31 - 1),
        ([5, 5, 5], 2, 5),
        ([4, 1, 4, 1], 3, 2),
        ([1, 3, 2, 4], 2, 2),
        ([8, 4, 2, 1], 4, 3),
        ([1, 2, 4, 8, 16], 5, 2),
        ([10, 20, 30, 40], 2, 10),
        ([1, 0, 1, 0], 2, 2),
        ([3, 1, 4, 1, 5, 9, 2, 6], 4, 3),
        ([100, 200, 300], 2, 7),
        ([6, 3, 5, 1, 4], 3, 2),
        ([2, 4, 8, 16, 32], 5, 3),
        ([0, 0, 1, 1, 2, 2], 3, 2),
        ([15, 10, 5, 0], 2, 5),
        ([7, 14, 21, 28], 4, 7),
        ([1, 2, 3], 10, 2),
        ([1, 2, 3], 2, 1),
        ([1, 2, 3, 4], 1, 2),
        ([5, 5, 5], 3, 5),
    ]

def gen_large(rng):
    sizes = [200000, 200000, 200000]
    ks = [5000, 5000, 5000]
    ds = [1, 999999937, 1000000000]
    out = []
    for n, k, d in zip(sizes, ks, ds):
        a = [rng.randrange(0, 2**31) for _ in range(n)]
        out.append((a, k, d))
    return out
