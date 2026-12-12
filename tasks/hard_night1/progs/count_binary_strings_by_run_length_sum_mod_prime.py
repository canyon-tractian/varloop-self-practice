SPEC = '''
Count binary strings of length n whose number of maximal alternating runs is prescribed modulo a given prime.

Signature:
count_binary_strings_by_run_length_sum_mod_prime(n, residue, prime)

Definitions:
- A binary string is a length-n string over the alphabet {'0', '1'}.
- A maximal alternating run is a maximal nonempty substring of constant bit.
- The run count of a string is the number of such runs.
- The function returns the number of binary strings of length n whose run count is congruent to `residue` modulo `prime`, modulo `prime`.

Rules:
- 1 <= n <= 10^18.
- `prime` is a prime number with 2 <= prime <= 1000000007.
- 0 <= residue < prime.
- Return a nonnegative integer modulo `prime`.
- The solution must handle the largest inputs in about one second.

Worked example:
count_binary_strings_by_run_length_sum_mod_prime(4, 2, 3) == 0
Reason: exactly six length-4 strings have two runs, and 6 % 3 == 0.
'''

ENTRY = "count_binary_strings_by_run_length_sum_mod_prime"

def brute(n, residue, prime):
    total = 1 << n
    count = 0
    for mask in range(total):
        s = format(mask, '0{}b'.format(n))
        runs = 1
        for i in range(1, n):
            if s[i] != s[i - 1]:
                runs += 1
        if runs % prime == residue:
            count += 1
    return count % prime

def gen_small(rng):
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23]
    out = [
        (1, 0, 2), (1, 1, 2), (1, 0, 3), (1, 2, 3),
        (2, 0, 2), (2, 1, 2), (2, 2, 3), (2, 4, 5),
        (3, 1, 2), (3, 2, 3), (3, 4, 5), (4, 2, 3),
        (4, 0, 2), (5, 3, 5), (5, 6, 7), (6, 4, 5),
        (7, 1, 11), (8, 2, 13), (9, 5, 7), (10, 3, 17),
        (10, 16, 17), (11, 6, 19), (12, 0, 23), (12, 22, 23),
        (6, 2, 3), (7, 3, 5), (8, 6, 7),
    ]
    while len(out) < 30:
        p = rng.choice(primes)
        n = rng.randint(1, 8)
        residue = rng.randint(0, p - 1)
        out.append((n, residue, p))
    return out

def gen_large(rng):
    return [
        (10 ** 18, 0, 2),
        (10 ** 18, 1, 1000000007),
        (10 ** 18, 1000000006, 1000000007),
    ]
