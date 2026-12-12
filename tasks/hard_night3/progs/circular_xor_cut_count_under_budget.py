SPEC = '''
circular_xor_cut_count_under_budget(n, budget)

A circular binary string of length n is a tuple x_0, ..., x_{n-1} with each x_i in {0, 1}; indices are taken modulo n.

A xor-zero cut at index i is the position between x_i and x_{(i+1) mod n} where x_i XOR x_{(i+1) mod n} = 0, equivalently where the two adjacent bits are equal. For n = 1, the single directed adjacency compares x_0 with x_0 and counts as one xor-zero cut. For n = 2, indices 0 and 1 both compare the same unordered pair and count separately.

Let c(x) be the number of indices i in [0, n) such that x_i == x_{(i+1) mod n}. Return the number of circular binary strings x of length n for which c(x) <= budget.

Input limits: 1 <= n <= 26 and 0 <= budget <= n. The largest allowed cases must be handled in about a second.

Worked example: circular_xor_cut_count_under_budget(3, 1) == 6. The qualifying strings are 001, 010, 011, 100, 101, and 110.
'''

ENTRY = "circular_xor_cut_count_under_budget"

def brute(n, budget):
    total = 0
    for mask in range(1 << n):
        bits = [(mask >> i) & 1 for i in range(n)]
        c = 0
        for i in range(n):
            if bits[i] == bits[(i + 1) % n]:
                c += 1
        if c <= budget:
            total += 1
    return total

def gen_small(rng):
    return [
        (1, 0), (1, 1),
        (2, 0), (2, 1), (2, 2),
        (3, 0), (3, 1), (3, 2), (3, 3),
        (4, 0), (4, 1), (4, 2), (4, 3), (4, 4),
        (5, 0), (5, 1), (5, 2), (5, 3), (5, 4), (5, 5),
        (6, 0), (6, 2), (6, 3), (6, 5), (6, 6),
        (7, 3), (8, 4),
    ]

def gen_large(rng):
    return [
        (26, 0),
        (26, 13),
        (26, 26),
    ]
