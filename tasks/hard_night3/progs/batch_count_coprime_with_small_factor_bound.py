SPEC = '''
batch_count_coprime_with_small_factor_bound(ns, primes)

Given a list `ns` of nonnegative integers and a list `primes` of distinct prime numbers, return a list of integers of the same length as `ns`. For each `n` in `ns`, return the number of integers `x` such that `1 <= x <= n` and no prime in `primes` divides `x`.

Rules:
- `ns` may be empty.
- `primes` may be empty.
- `primes` contains distinct primes only.
- `n` may be `0`; then the answer for that `n` is `0`.
- Return a plain list of Python integers.

Input size limits:
- `len(ns) <= 1000`
- `0 <= n <= 10**18`
- `len(primes) <= 15`
- Each prime is at most `1000`.
- A solution must handle the largest allowed inputs in about one second.

Worked example:
`batch_count_coprime_with_small_factor_bound([10, 20], [2, 3])` returns `[3, 7]`.
'''

ENTRY = "batch_count_coprime_with_small_factor_bound"

def brute(ns, primes):
    answers = []
    for n in ns:
        count = 0
        for x in range(1, n + 1):
            ok = True
            for p in primes:
                if x % p == 0:
                    ok = False
                    break
            if ok:
                count += 1
        answers.append(count)
    return answers

def gen_small(rng):
    cases = [
        ([], [2]),
        ([0], [2]),
        ([1], [2]),
        ([1], []),
        ([5], []),
        ([10], [2, 3]),
        ([20], [2, 3]),
        ([10], [5]),
        ([10], [7]),
        ([10], [11]),
        ([10], [2, 3, 5, 7]),
        ([30], [2, 3, 5]),
        ([7], [7]),
        ([1, 2, 3, 4], [2]),
        ([2, 4, 6, 8], [2]),
        ([9], [3]),
        ([12], [2, 3]),
        ([13], [2, 3, 5]),
        ([25], [5]),
        ([8], [2]),
        ([6], [2, 3]),
        ([15], [3, 5]),
        ([21], [3, 7]),
        ([35], [5, 7]),
        ([49], [7]),
        ([100], [2, 3, 5, 7]),
    ]
    small_primes = [2, 3, 5, 7, 11, 13]
    for _ in range(20):
        ns = [rng.randint(0, 30) for _ in range(rng.randint(0, 4))]
        primes = rng.sample(small_primes, rng.randint(0, 4))
        cases.append((ns, primes))
    return cases

def gen_large(rng):
    primes_a = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    primes_b = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 53]
    primes_c = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 59]
    return [
        ([10**18 + i * 7 for i in range(300)], primes_a),
        ([10**18 + i for i in range(300)], primes_b),
        ([10**18 - i for i in range(300)], primes_c),
    ]
