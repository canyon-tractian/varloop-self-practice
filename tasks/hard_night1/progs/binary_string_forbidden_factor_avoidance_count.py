SPEC = '''
binary_string_forbidden_factor_avoidance_count(n, forbidden)

Count binary strings of length n that do NOT contain the nonempty binary string `forbidden` as a contiguous substring.

Rules:
- n is an integer with 0 <= n <= 10**18.
- forbidden is a nonempty binary string with length 1 <= len(forbidden) <= 32.
- The answer is the number of length-n binary strings avoiding `forbidden`, modulo 1000000007.
- For n = 0, the empty string avoids every forbidden factor, so return 1.
- If len(forbidden) > n, return 2**n mod 1000000007.
- The solution must handle the largest sizes in about one second.

Worked example:
binary_string_forbidden_factor_avoidance_count(3, '11') == 5
because the avoiding strings are 000, 001, 010, 100, and 101.
'''

ENTRY = "binary_string_forbidden_factor_avoidance_count"

def brute(n, forbidden):
    count = 0
    for bits in itertools.product('01', repeat=n):
        s = ''.join(bits)
        if forbidden not in s:
            count += 1
    return count % 1000000007

def gen_small(rng):
    return [
        (0, '0'), (0, '1'), (0, '01'),
        (1, '0'), (1, '1'), (1, '00'), (1, '11'),
        (2, '0'), (2, '1'), (2, '00'), (2, '11'), (2, '01'), (2, '10'),
        (3, '00'), (3, '11'), (3, '01'), (3, '10'), (3, '000'), (3, '111'),
        (4, '00'), (4, '11'), (4, '01'), (4, '10'), (4, '000'), (4, '001'),
        (5, '00'), (5, '11'), (5, '01'), (5, '10'), (5, '000'), (5, '001'),
        (6, '00'), (6, '11'), (6, '01'), (6, '10'), (6, '000'), (6, '001'), (6, '010'),
    ]

def gen_large(rng):
    return [
        (10**18, '11'),
        (10**18, '000'),
        (10**18, '0' * 31 + '1'),
    ]
