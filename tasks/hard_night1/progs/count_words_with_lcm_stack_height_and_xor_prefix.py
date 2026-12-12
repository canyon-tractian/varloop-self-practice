import math

SPEC = '''
count_words_with_lcm_stack_height_and_xor_prefix(n, m, L, target)

Count the number of binary words of length exactly n over {0, 1} that satisfy all of the following rules.

Process each word from left to right. Maintain three values:
- h: stack height, initially 0.
- c: prefix LOCM, initially 1.
- p: prefix XOR, initially 0.

For each bit b, in order:
- If b == 1: increase h by 1; set v = h after the increase.
- If b == 0: if h > 0, set v = h before decrementing h and then decrement h by 1; otherwise set v = 1.
- Update c = lcm(c, v).
- Update p = p XOR b.
- After every prefix, require h <= m and c <= L; otherwise the word is invalid.

The empty word has h = 0, c = 1, p = 0.

Return the number of valid words whose final p equals target.

Input limits:
- 0 <= n <= 50000
- 1 <= m <= 4
- 1 <= L <= 12
- target is 0 or 1

The solution must handle the largest sizes, such as n = 50000, m = 4, L = 12, in about a second.

Worked example:
count_words_with_lcm_stack_height_and_xor_prefix(2, 1, 2, 0) == 1

Only the word "00" is valid: after processing it, h = 0, c = 1, p = 0.
'''

ENTRY = "count_words_with_lcm_stack_height_and_xor_prefix"

def brute(n, m, L, target):
    count = 0
    for mask in range(1 << n):
        h = 0
        c = 1
        p = 0
        ok = True
        for i in range(n):
            b = (mask >> (n - 1 - i)) & 1
            if b == 1:
                h += 1
                v = h
            else:
                if h > 0:
                    v = h
                    h -= 1
                else:
                    v = 1
            c = math.lcm(c, v)
            p ^= b
            if h > m or c > L:
                ok = False
                break
        if ok and p == target:
            count += 1
    return count

def gen_small(rng):
    return [
        (0, 1, 1, 0),
        (0, 1, 1, 1),
        (0, 4, 12, 0),
        (1, 1, 1, 0),
        (1, 1, 1, 1),
        (1, 4, 12, 1),
        (2, 1, 1, 0),
        (2, 1, 1, 1),
        (2, 2, 2, 0),
        (2, 2, 2, 1),
        (2, 3, 6, 1),
        (3, 1, 1, 0),
        (3, 1, 1, 1),
        (3, 2, 2, 0),
        (3, 2, 2, 1),
        (3, 2, 6, 0),
        (3, 2, 6, 1),
        (3, 3, 6, 1),
        (4, 1, 1, 0),
        (4, 1, 1, 1),
        (4, 2, 2, 0),
        (4, 2, 2, 1),
        (4, 2, 6, 0),
        (4, 2, 6, 1),
        (4, 3, 6, 1),
        (4, 4, 12, 0),
        (5, 2, 6, 1),
        (5, 3, 12, 0),
        (5, 4, 12, 1),
        (6, 2, 6, 0),
    ]

def gen_large(rng):
    return [
        (50000, 4, 12, 0),
        (50000, 4, 12, 1),
        (50000, 4, 12, 0),
    ]
