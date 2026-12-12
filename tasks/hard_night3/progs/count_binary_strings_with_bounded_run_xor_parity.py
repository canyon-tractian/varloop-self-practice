SPEC = '''
count_binary_strings_with_bounded_run_xor_parity(n, r, parity)

Count binary strings of length n that satisfy both conditions:
1. The number of runs in the string is at most r. A run is a maximal nonempty block of equal bits. The empty string has 0 runs.
2. The parity of the alternating bit count equals parity. The alternating bit count is the number of indices i from 2 to n such that s[i-1] = '0' and s[i] = '1'. Its parity is that number modulo 2.

Return the number of such strings.

Input limits: 0 <= n <= 1000, 0 <= r <= 30, parity is 0 or 1. The solution must handle the largest allowed sizes in about a second.

Worked example:
count_binary_strings_with_bounded_run_xor_parity(3, 2, 0) == 4
The qualifying strings are 000, 100, 110, and 111.
'''

ENTRY = "count_binary_strings_with_bounded_run_xor_parity"

def brute(n, r, parity):
    count = 0
    for mask in range(1 << n):
        bits = [(mask >> (n - 1 - i)) & 1 for i in range(n)]
        runs = 0
        alternating_bit_count = 0
        prev = None
        for b in bits:
            if prev is None or b != prev:
                runs += 1
                if prev == 0 and b == 1:
                    alternating_bit_count += 1
                prev = b
        if runs <= r and (alternating_bit_count % 2) == parity:
            count += 1
    return count

def gen_small(rng):
    return [
        (0, 0, 0), (0, 0, 1), (0, 3, 1),
        (1, 0, 0), (1, 0, 1), (1, 1, 0), (1, 1, 1), (1, 5, 0),
        (2, 1, 0), (2, 1, 1), (2, 2, 0), (2, 2, 1), (2, 5, 0),
        (3, 1, 0), (3, 1, 1), (3, 2, 0), (3, 2, 1), (3, 3, 0), (3, 3, 1), (3, 4, 1),
        (4, 2, 0), (4, 2, 1), (4, 3, 0), (4, 3, 1), (4, 4, 0), (4, 4, 1),
        (5, 2, 1), (5, 3, 0), (5, 4, 1), (6, 3, 0), (7, 4, 1),
    ]

def gen_large(rng):
    return [
        (1000, 30, 0),
        (1000, 30, 1),
        (1000, 29, 1),
    ]
