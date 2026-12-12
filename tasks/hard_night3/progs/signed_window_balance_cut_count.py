SPEC = '''
signed_window_balance_cut_count(a, w, x)

Given a signed integer stream a of length n, a nonnegative integer window size w, and a nonnegative integer xor-weight limit x, count the cut positions i in {0, 1, ..., n}.

For cut i:
- left window = a[max(0, i - w):i]
- right window = a[i:min(n, i + w)]
- L = sum(left window), R = sum(right window)
- l = abs(L), r = abs(R)
- A value is nonnegative when it is >= 0, otherwise negative.
- The cut is balanced when L and R have the same sign and the number of set bits in the binary representation of l ^ r is at most x.

Return the number of balanced cuts.

Input limits:
- 0 <= n <= 200000
- 0 <= w <= 50000
- 0 <= x <= 64
- each |a[i]| <= 1000000000
- A correct solution must handle the largest inputs in about one second.

Worked example:
a = [3, -1, 4, 1, 5], w = 2, x = 1
Balanced cuts are i = 0, 1, and 4, so the return value is 3.
'''

ENTRY = "signed_window_balance_cut_count"

def brute(a, w, x):
    n = len(a)
    count = 0
    for i in range(n + 1):
        left = a[max(0, i - w):i]
        right = a[i:min(n, i + w)]
        L = sum(left)
        R = sum(right)
        l = abs(L)
        r = abs(R)
        same_sign = (L >= 0 and R >= 0) or (L < 0 and R < 0)
        if same_sign and (l ^ r).bit_count() <= x:
            count += 1
    return count

def gen_small(rng):
    cases = [
        ([], 1, 0),
        ([], 5, 3),
        ([0], 1, 0),
        ([0], 2, 5),
        ([7], 1, 2),
        ([7], 1, 1),
        ([-4], 1, 2),
        ([-4], 1, 1),
        ([2, -2], 1, 0),
        ([2, -2], 2, 0),
        ([1, 2, 3], 1, 1),
        ([5, -5, 5], 2, 0),
        ([10, -10, 10, -10], 2, 3),
        ([1, 1, 1, 1], 2, 0),
        ([-1, -1, -1], 1, 0),
        ([8, 4, 2, 1], 2, 4),
        ([1000000000, -1000000000], 1, 0),
        ([1000000000, 1000000000], 1, 0),
        ([1, 2], 0, 0),
    ]
    for _ in range(12):
        n = rng.randint(0, 6)
        a = [rng.randint(-20, 20) for _ in range(n)]
        w = rng.randint(0, 4)
        x = rng.randint(0, 4)
        cases.append((a, w, x))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        a = [rng.randint(-1000000000, 1000000000) for _ in range(200000)]
        cases.append((a, 50000, 3))
    return cases
