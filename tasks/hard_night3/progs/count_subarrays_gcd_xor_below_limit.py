SPEC = '''count_subarrays_gcd_xor_below_limit(a, L): Given a list a of n nonnegative integers and integer L, where 0 <= L <= 1, count subarrays [i, j] (0-based inclusive) such that gcd(a[i], a[j]) < L and the xor of the interior elements a[i+1:j] is < L. For a length-1 subarray, the interior xor is 0 and the endpoint gcd is gcd(a[i], a[i]) = a[i]. For a length-2 subarray, the interior xor is 0. gcd(0, 0) = 0. Return an integer. Input limits: 0 <= n <= 200000, L is 0 or 1, and 0 <= a[i] <= 10^9. The solution must handle the largest sizes in about a second. Example: count_subarrays_gcd_xor_below_limit([0, 5, 5, 0], 1) == 3.'''
ENTRY = "count_subarrays_gcd_xor_below_limit"

def brute(a, L):
    n = len(a)
    if L <= 0:
        return 0
    count = 0
    for i in range(n):
        for j in range(i, n):
            x = a[i]
            y = a[j]
            while y:
                x, y = y, x % y
            if x >= L:
                continue
            interior_xor = 0
            for k in range(i + 1, j):
                interior_xor ^= a[k]
            if interior_xor >= L:
                continue
            count += 1
    return count

def gen_small(rng):
    return [
        ([], 1),
        ([], 0),
        ([0], 1),
        ([0], 0),
        ([1], 1),
        ([0, 0], 1),
        ([0, 0], 0),
        ([0, 1, 0], 1),
        ([0, 5, 5, 0], 1),
        ([0, 5, 6, 0], 1),
        ([0, 5, 5, 7, 7, 0], 1),
        ([0, 1, 1, 0], 1),
        ([0, 2, 2, 0], 1),
        ([0, 3, 3, 3, 3, 0], 1),
        ([0, 3, 3, 3, 0], 1),
        ([0, 0, 0], 1),
        ([0, 1, 0, 1, 0], 1),
        ([0, 1, 1, 1, 1, 0], 1),
        ([0, 1, 1, 1, 0], 1),
        ([0, 2, 3, 1, 0], 1),
        ([0, 2, 3, 2, 0], 1),
        ([0, 4, 5, 1, 0], 1),
        ([0, 4, 5, 2, 0], 1),
        ([0, 5, 5, 0], 0),
        ([0, 1, 0, 1, 0], 0),
        ([0, 0, 0], 0),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        a = [0 if rng.random() < 0.5 else rng.randint(1, 10 ** 9) for _ in range(n)]
        cases.append((a, 1))
    return cases
