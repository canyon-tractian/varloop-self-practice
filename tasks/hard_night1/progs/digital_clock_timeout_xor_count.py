import itertools

SPEC = '''
digital_clock_timeout_xor_count(n, b, q, B)

Return the number of valid assignments of direction codes to n cyclic clock positions.

Rules:
- Direction codes are integers from 0 to 2^b - 1.
- An assignment is a tuple (d_0, ..., d_{n-1}).
- Validity: for every i modulo n, d_i != d_((i + 1) % n).
- parity(x) is the number of 1-bits in the binary representation of x, modulo 2.
- The parity XOR of an assignment is XOR_i parity(d_i). It must equal q.
- The budget is the number of positions with d_i != 0; it must be at most B.
- Return the count as a Python integer.

Input limits:
- 1 <= n <= 2000
- 1 <= b <= 5
- q is 0 or 1
- 0 <= B <= n
- The largest inputs must be solvable in about a second.

Worked example:
digital_clock_timeout_xor_count(2, 1, 1, 2) == 2
The valid assignments are (0, 1) and (1, 0); each has parity XOR 1 and one nonzero code.
'''

ENTRY = "digital_clock_timeout_xor_count"

def brute(n, b, q, B):
    size = 1 << b
    codes = list(range(size))

    def parity(x):
        return bin(x).count("1") & 1

    total = 0
    for tup in itertools.product(codes, repeat=n):
        ok = True
        for i in range(n):
            if tup[i] == tup[(i + 1) % n]:
                ok = False
                break
        if not ok:
            continue
        nonzero = sum(1 for x in tup if x != 0)
        if nonzero > B:
            continue
        parity_xor = 0
        for x in tup:
            parity_xor ^= parity(x)
        if parity_xor == q:
            total += 1
    return total

def gen_small(rng):
    return [
        (1, 1, 0, 0),
        (1, 1, 1, 0),
        (1, 1, 0, 1),
        (2, 1, 0, 0),
        (2, 1, 1, 0),
        (2, 1, 0, 1),
        (2, 1, 1, 1),
        (2, 1, 0, 2),
        (2, 1, 1, 2),
        (3, 1, 0, 0),
        (3, 1, 1, 0),
        (3, 1, 0, 1),
        (3, 1, 1, 1),
        (3, 1, 0, 2),
        (3, 1, 1, 2),
        (3, 1, 0, 3),
        (3, 1, 1, 3),
        (4, 1, 0, 0),
        (4, 1, 1, 0),
        (4, 1, 0, 1),
        (4, 1, 1, 1),
        (4, 1, 0, 2),
        (4, 1, 1, 2),
        (4, 1, 0, 4),
        (4, 2, 1, 2),
        (5, 2, 0, 3),
        (6, 2, 1, 4),
        (5, 3, 1, 2),
        (4, 3, 0, 4),
        (6, 1, 1, 6),
    ]

def gen_large(rng):
    return [
        (2000, 5, 1, 6),
        (1500, 5, 0, 5),
        (2000, 4, 1, 6),
    ]
