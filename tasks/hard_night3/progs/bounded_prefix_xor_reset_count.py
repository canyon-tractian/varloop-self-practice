SPEC = '''
bounded_prefix_xor_reset_count(s, m, q, B)

Given a binary string s of length n, a power-of-two modulus m (1 <= m <= 32), an integer q with 0 <= q < m, and an integer B with 0 <= B <= 2, consider every prefix of s, including the empty prefix.

For prefix length i, let a_i be the integer formed by the first i bits of s, with a_0 = 0. Let x_i be the XOR of a_1, a_2, ..., a_i, with x_0 = 0. Let reset_i be the number of nonempty prefixes j <= i for which x_j mod m == 0.

Return the number of prefixes i in [0, n] such that x_i mod m == q and reset_i <= B.

Input limits: 0 <= n <= 200000; s contains only '0' and '1'; m is a power of two from 1 to 32; 0 <= q < m; 0 <= B <= 2. A solution must handle n = 200000 in about one second.

Worked example: bounded_prefix_xor_reset_count("101", 2, 1, 1) returns 2.
'''

ENTRY = "bounded_prefix_xor_reset_count"

def brute(s, m, q, B):
    n = len(s)
    a = [0]
    for i in range(n):
        a.append((a[-1] << 1) | (1 if s[i] == '1' else 0))

    x = [0]
    reset = [0]
    for i in range(1, n + 1):
        x.append(x[-1] ^ a[i])
        reset.append(reset[-1] + (1 if (x[-1] % m) == 0 else 0))

    count = 0
    for i in range(n + 1):
        if (x[i] % m) == q and reset[i] <= B:
            count += 1
    return count

def gen_small(rng):
    return [
        ("", 1, 0, 0),
        ("", 2, 0, 0),
        ("", 2, 1, 0),
        ("0", 2, 0, 0),
        ("0", 2, 0, 1),
        ("1", 2, 1, 0),
        ("1", 2, 0, 0),
        ("00", 2, 0, 0),
        ("01", 2, 1, 1),
        ("10", 2, 1, 1),
        ("11", 2, 0, 2),
        ("010", 4, 1, 1),
        ("101", 2, 1, 1),
        ("111", 4, 3, 2),
        ("000", 2, 0, 0),
        ("1111", 4, 0, 1),
        ("0101", 4, 2, 2),
        ("1100", 8, 4, 1),
        ("1010", 2, 0, 0),
        ("0110", 4, 2, 0),
        ("1001", 8, 1, 2),
        ("0011", 4, 3, 1),
        ("1110", 2, 0, 1),
        ("1011", 4, 3, 0),
        ("0111", 8, 7, 2),
        ("0001", 2, 1, 0),
        ("1000", 4, 0, 0),
        ("111111", 2, 1, 2),
        ("010101", 4, 1, 1),
        ("101010", 8, 5, 2),
    ]

def gen_large(rng):
    return [
        ("1" * 200000, 32, 5, 2),
        ("0" * 200000, 16, 15, 2),
        ("10" * 100000, 8, 0, 2),
    ]
