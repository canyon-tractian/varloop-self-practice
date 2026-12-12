SPEC = '''
linear_recurrence_modular_term_find_index(coefficients, initial, target, limit, modulus)

You are given a fixed-order linear recurrence over a prime modulus. Let k = len(coefficients) = len(initial), with 1 <= k <= 4. The initial terms are a_0, ..., a_{k-1} = initial[0], ..., initial[k-1]. For n >= k,

    a_n = (sum_{i=0}^{k-1} (coefficients[i] mod modulus) * a_{n-1-i}) mod modulus.

All indices are 0-based. Inputs are already reduced: 0 <= initial[i] < modulus, 0 <= target < modulus, modulus is prime and at most 1000000007, and 0 <= limit <= 10^18. Coefficients are nonnegative integers and are reduced modulo modulus during evaluation.

Return the smallest index n with 0 <= n <= limit such that a_n == target. If no such index exists, return -1.

Input size limits: k <= 4, modulus <= 1000000007, limit <= 10^18. The solution must handle the largest sizes in about a second.

Worked example:
    linear_recurrence_modular_term_find_index([1, 1], [0, 1], 3, 10, 7)
returns 4, because the sequence modulo 7 is 0, 1, 1, 2, 3, ... and the first occurrence of 3 is at index 4.
'''

ENTRY = "linear_recurrence_modular_term_find_index"

def brute(coefficients, initial, target, limit, modulus):
    k = len(coefficients)
    vals = [x % modulus for x in initial]
    target %= modulus
    for n in range(0, limit + 1):
        if n < k:
            val = vals[n]
        else:
            val = 0
            for i in range(k):
                val += (coefficients[i] % modulus) * vals[n - 1 - i]
            val %= modulus
            vals.append(val)
        if val == target:
            return n
    return -1

def gen_small(rng):
    tuples = [
        ([1], [5], 5, 0, 7),
        ([1], [5], 5, 3, 7),
        ([1], [5], 6, 3, 7),
        ([0], [9], 0, 5, 11),
        ([0], [0], 0, 0, 13),
        ([1, 1], [0, 1], 3, 10, 7),
        ([1, 1], [0, 1], 3, 3, 7),
        ([2, 3], [1, 4], 5, 8, 11),
        ([1, 2, 3], [1, 2, 3], 0, 20, 5),
        ([1, 1, 1], [1, 1, 1], 0, 30, 2),
        ([1, 1], [1, 1], 0, 10, 2),
        ([5, 5, 5], [1, 2, 3], 0, 15, 7),
        ([1, 0, 1], [2, 3, 4], 1, 12, 11),
        ([3, 1, 2], [4, 5, 6], 7, 25, 13),
        ([1, 1], [0, 0], 0, 5, 7),
        ([1, 1], [0, 0], 1, 5, 7),
        ([1, 1], [2, 3], 5, 6, 7),
        ([1, 1], [2, 3], 5, 1, 7),
        ([2, 2], [3, 4], 1, 10, 7),
        ([1, 2], [5, 6], 0, 20, 13),
        ([2, 1], [7, 8], 9, 20, 11),
        ([1, 1, 1, 1], [1, 2, 3, 4], 0, 30, 7),
        ([1, 1, 1, 1], [1, 1, 1, 1], 0, 40, 5),
        ([1, 1], [1, 1], 0, 100, 3),
        ([1, 1], [1, 1], 2, 100, 3),
        ([1, 1], [1, 1], 1, 100, 3),
        ([1, 1], [1, 1], 2, 2, 3),
        ([1, 1], [1, 1], 2, 1, 3),
        ([1, 1], [1, 1], 0, 7, 3),
        ([1, 1], [1, 1], 1, 6, 3),
        ([1, 1], [1, 1], 2, 3, 3),
        ([1, 1], [1, 1], 2, 2, 3),
    ]
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    for _ in range(10):
        k = rng.randint(1, 3)
        mod = rng.choice(primes)
        coeffs = [rng.randint(0, mod - 1) for _ in range(k)]
        init = [rng.randint(0, mod - 1) for _ in range(k)]
        target = rng.randint(0, mod - 1)
        limit = rng.randint(0, 25)
        tuples.append((coeffs, init, target, limit, mod))
    return tuples

def gen_large(rng):
    mod = 1000000007
    tuples = []
    for _ in range(3):
        k = 4
        coeffs = [rng.randint(0, mod - 1) for _ in range(k)]
        init = [rng.randint(0, mod - 1) for _ in range(k)]
        target = rng.randint(0, mod - 1)
        limit = 10 ** 18
        tuples.append((coeffs, init, target, limit, mod))
    return tuples
