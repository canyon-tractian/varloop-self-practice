SPEC = '''Compute the n-th term of an order-m linear recurrence modulo p.

Signature: modulo_recurrence_jump_dag(coeffs, init, n, mod) -> int

Rules:
- coeffs is a list of m integers c_1, ..., c_m, each with 0 <= c_j < mod.
- init is a list of m integers a_0, ..., a_{m-1}, each with 0 <= a_i < mod.
- For i >= m, a_i = (sum_{j=1..m} c_j * a_{i-j}) mod mod.
- n is an integer with 0 <= n <= 10^18.
- mod is an integer with 2 <= mod <= 10^9 + 7.
- 1 <= m <= 64.
- Return a_n mod mod as a Python int.
- Inputs are guaranteed valid.

Limits: the largest tests use m = 64, n near 10^18, and mod near 10^9 + 7. All three large tests must finish in about a second.

Worked example: modulo_recurrence_jump_dag([1, 1], [0, 1], 10, 1000) returns 55.'''

ENTRY = "modulo_recurrence_jump_dag"

def brute(coeffs, init, n, mod):
    m = len(coeffs)
    a = [x % mod for x in init]
    if n < m:
        return a[n] % mod
    while len(a) <= n:
        i = len(a)
        total = 0
        for j in range(m):
            total += (coeffs[j] % mod) * a[i - 1 - j]
        a.append(total % mod)
    return a[n] % mod

def gen_small(rng):
    cases = [
        ([1], [5], 0, 7),
        ([1], [5], 1, 7),
        ([1], [5], 2, 7),
        ([0], [3], 5, 10),
        ([2, 3], [1, 2], 0, 5),
        ([2, 3], [1, 2], 1, 5),
        ([2, 3], [1, 2], 2, 5),
        ([2, 3], [1, 2], 3, 5),
        ([2, 3], [1, 2], 4, 5),
        ([1, 1], [0, 1], 10, 1000),
        ([1, 1], [0, 1], 20, 7),
        ([5, 5, 5], [1, 2, 3], 6, 11),
        ([1, 2, 3, 4], [9, 8, 7, 6], 5, 13),
        ([0, 0, 0], [7, 8, 9], 10, 17),
        ([1, 0, 1], [4, 5, 6], 7, 19),
        ([3], [0], 30, 2),
        ([1], [1], 25, 2),
        ([2], [1], 15, 3),
        ([1, 1, 1], [1, 1, 1], 8, 10),
        ([4, 1, 2], [0, 0, 0], 9, 9),
        ([1, 1], [5, 5], 12, 100),
        ([7], [3], 4, 1000),
    ]
    for _ in range(8):
        m = rng.randint(1, 4)
        mod = rng.randint(2, 50)
        coeffs = [rng.randint(0, mod - 1) for _ in range(m)]
        init = [rng.randint(0, mod - 1) for _ in range(m)]
        n = rng.randint(0, 25)
        cases.append((coeffs, init, n, mod))
    return cases

def gen_large(rng):
    mod = 10 ** 9 + 7
    m = 64
    ns = [10 ** 18, 999999999999999999, 500000000000000000]
    cases = []
    for n in ns:
        coeffs = [rng.randint(0, mod - 1) for _ in range(m)]
        init = [rng.randint(0, mod - 1) for _ in range(m)]
        cases.append((coeffs, init, n, mod))
    return cases
