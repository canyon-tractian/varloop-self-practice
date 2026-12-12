SPEC = '''
modular_power_frequency_rank_under_digit_product(p, a, r, b, n)

Compute, for i = 0, 1, ..., n-1, the residue v_i = pow(a, i, p).

For each v_i:
- take its decimal representation without leading zeros;
- pad it on the left with zeros until its length is a multiple of b;
- split it into consecutive blocks of length b from left to right;
- for each block, compute the digit product, i.e. the product of its decimal digits; a block containing digit 0 has digit product 0;
- the digit-product witness for i is the tuple of block digit products, left to right.

For a prefix length t with 0 <= t <= n, the multiset of witnesses is the list of witnesses for i = 0, ..., t-1. Its rank is the number of distinct witnesses in that multiset.

Return the tuple (distinct_power_residues, first_t), where:
- distinct_power_residues is the number of distinct v_i for i = 0, ..., n-1;
- first_t is the smallest t in [0, n] such that the rank of the witnesses for i = 0, ..., t-1 is at least r;
- if no such t exists, first_t is n + 1.

If r = 0, then first_t = 0.

Input limits:
- p is a prime, 2 <= p <= 2147483647;
- 0 <= a < p;
- 0 <= r <= n + 1;
- 1 <= b <= 4;
- 0 <= n <= 150000.
The largest n is 150000, and the solution must handle the largest cases in about a second.

Worked example:
modular_power_frequency_rank_under_digit_product(5, 2, 3, 1, 5)
powers: 1, 2, 4, 3, 1
distinct residues: 4
witnesses with b = 1: (1,), (2,), (4,), (3,), (1,)
prefix ranks: t=1 -> 1, t=2 -> 2, t=3 -> 3
returns (4, 3).
'''

ENTRY = "modular_power_frequency_rank_under_digit_product"

def brute(p, a, r, b, n):
    def witness(v):
        s = str(v)
        pad = (-len(s)) % b
        s = "0" * pad + s
        wit = []
        for i in range(0, len(s), b):
            block = s[i:i + b]
            prod = 1
            for ch in block:
                prod *= ord(ch) - ord("0")
            wit.append(prod)
        return tuple(wit)

    seen = set()
    wits = []
    for i in range(n):
        v = pow(a, i, p)
        seen.add(v)
        wits.append(witness(v))

    for t in range(0, n + 1):
        if len(set(wits[:t])) >= r:
            return (len(seen), t)
    return (len(seen), n + 1)

def gen_small(rng):
    return [
        (5, 2, 0, 1, 0),
        (5, 2, 1, 1, 0),
        (2, 0, 1, 1, 1),
        (2, 1, 1, 1, 3),
        (2, 0, 2, 1, 2),
        (3, 2, 2, 1, 4),
        (5, 2, 3, 1, 5),
        (7, 3, 4, 2, 6),
        (11, 2, 2, 2, 5),
        (13, 5, 2, 1, 4),
        (17, 3, 3, 2, 6),
        (19, 4, 0, 1, 3),
        (23, 6, 4, 1, 6),
        (29, 7, 3, 2, 5),
        (31, 3, 2, 1, 7),
        (37, 5, 5, 1, 8),
        (41, 6, 2, 2, 4),
        (43, 4, 3, 1, 6),
        (47, 2, 4, 2, 7),
        (53, 5, 2, 1, 5),
        (59, 3, 3, 2, 6),
        (61, 7, 2, 1, 4),
        (67, 2, 5, 1, 9),
        (71, 4, 3, 2, 5),
        (73, 3, 2, 1, 6),
        (79, 5, 4, 1, 7),
        (83, 2, 2, 2, 4),
        (89, 6, 3, 1, 6),
        (97, 4, 2, 2, 5),
        (29, 0, 1, 1, 3),
        (31, 1, 1, 1, 2),
        (13, 0, 1, 2, 2),
        (7, 3, 1, 4, 2),
        (11, 2, 1, 4, 2),
        (13, 5, 1, 4, 2),
    ]

def gen_large(rng):
    p = 2147483647
    n = 150000
    out = []
    for _ in range(3):
        a = rng.randrange(2, p)
        r = rng.randint(1, 20)
        b = rng.choice([2, 3, 4])
        out.append((p, a, r, b, n))
    return out
