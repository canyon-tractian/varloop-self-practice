```python
import random

SPEC = '''
longest_xor_descending_suffix_count(s, mask, r)

You are given a binary string s of length n, a nonnegative integer mask with 0 <= mask < 2^n, and an integer r with 1 <= r <= n.

For every suffix t of s whose length is at least r, compute:

    y = int(t, 2) XOR (mask mod 2^len(t))

Call t good if the binary representation of y is a single 1 followed by zeros, i.e. y is a power of two.

Return the number of good suffixes.

Input limits: 1 <= n <= 200000, 0 <= mask < 2^n, 1 <= r <= n. The solution must handle the largest sizes in about a second.

Worked example:
    s = '100'
    mask = 1
    r = 2

    Suffix '00' has length 2: y = 0 XOR (1 mod 4) = 1, which is good.
    Suffix '100' has length 3: y = 4 XOR 1 = 5, whose binary form is '101', not good.

    Return 1.
'''

ENTRY = "longest_xor_descending_suffix_count"

def brute(s, mask, r):
    n = len(s)
    count = 0
    for i in range(0, n - r + 1):
        t = s[i:]
        length = len(t)
        y = int(t, 2) ^ (mask & ((1 << length) - 1))
        if y > 0 and (y & (y - 1)) == 0:
            count += 1
    return count

def gen_small(rng):
    cases = [
        ('0', 0, 1),
        ('0', 1, 1),
        ('1', 0, 1),
        ('1', 1, 1),
        ('00', 0, 1),
        ('00', 1, 1),
        ('00', 2, 1),
        ('00', 3, 1),
        ('01', 0, 1),
        ('10', 0, 1),
        ('11', 0, 1),
        ('01', 1, 1),
        ('10', 2, 1),
        ('11', 3, 1),
        ('00', 3, 2),
        ('01', 2, 2),
        ('10', 1, 2),
        ('11', 2, 2),
        ('00', 2, 2),
        ('01', 3, 2),
        ('10', 3, 2),
        ('11', 1, 2),
        ('01', 1, 2),
        ('10', 2, 2),
        ('00', 1, 2),
        ('11', 0, 2),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 6)
        s = ''.join(rng.choice('01') for _ in range(n))
        mask = rng.randrange(0, 1 << n)
        r = rng.randint(1, n)
        cases.append((s, mask, r))
    return cases

def gen_large(rng):
    cases = []
    for r in (50000, 100000, 150000):
        n = 200000
        s = ''.join(rng.choice('01') for _ in range(n))
        mask = rng.randrange(0, 1 << n)
        cases.append((s, mask, r))
    return