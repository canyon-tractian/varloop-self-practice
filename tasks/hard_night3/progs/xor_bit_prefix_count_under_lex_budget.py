SPEC = '''
xor_bit_prefix_count_under_lex_budget(n, budget, k)

Given an integer n >= 0, a budget string budget of length n over the alphabet {'0', '1'}, and an integer 0 <= k <= n, count the bit strings s of length n such that:
1. s is lexicographically at most budget, using '0' < '1'; and
2. the prefix xor weight of s is at most k.

The prefix xor weight of s is defined as follows: let p_0 = 0 and p_i = p_{i-1} xor s_i for i = 1..n, where s_i is the i-th bit of s. The prefix xor weight is sum_{i=1}^n p_i, i.e. the number of positions i whose prefix parity p_i is 1.

Return the number of such bit strings as an integer.

Limits: 0 <= n <= 3000, len(budget) = n, 0 <= k <= n. A solution must handle the largest sizes in about a second.

Worked example:
xor_bit_prefix_count_under_lex_budget(3, '101', 1) == 3
The qualifying strings are '000', '001', and '011'.
'''

ENTRY = "xor_bit_prefix_count_under_lex_budget"

def brute(n, budget, k):
    if n == 0:
        return 1 if k >= 0 else 0

    def prefix_xor_weight(s):
        p = 0
        w = 0
        for ch in s:
            p ^= 1 if ch == '1' else 0
            if p:
                w += 1
        return w

    count = 0
    for mask in range(1 << n):
        s = format(mask, '0{}b'.format(n))
        if s <= budget and prefix_xor_weight(s) <= k:
            count += 1
    return count

def gen_small(rng):
    return [
        (0, '', 0),
        (1, '0', 0),
        (1, '0', 1),
        (1, '1', 0),
        (1, '1', 1),
        (2, '00', 0),
        (2, '00', 1),
        (2, '00', 2),
        (2, '01', 0),
        (2, '01', 1),
        (2, '01', 2),
        (2, '10', 0),
        (2, '10', 1),
        (2, '10', 2),
        (2, '11', 0),
        (2, '11', 1),
        (2, '11', 2),
        (3, '000', 0),
        (3, '000', 3),
        (3, '111', 0),
        (3, '111', 3),
        (3, '101', 1),
        (3, '101', 2),
        (4, '0101', 1),
        (4, '0101', 4),
        (4, '1111', 0),
        (4, '0000', 2),
    ]

def gen_large(rng):
    def rand_budget(n):
        return ''.join(rng.choice('01') for _ in range(n))

    return [
        (3000, rand_budget(3000), 1500),
        (3000, rand_budget(3000), 3000),
        (3000, rand_budget(3000), 0),
    ]
