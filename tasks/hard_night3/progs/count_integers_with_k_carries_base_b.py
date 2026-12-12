import random

SPEC = '''
count_integers_with_k_carries_base_b(lo, hi, mask, base, k)

Count integers x with lo <= x <= hi such that adding mask to x in base `base` produces exactly k carries.

Rules:
- lo, hi, and mask are nonnegative integers. If lo > hi, return 0.
- base is an integer from 2 to 10.
- k is a nonnegative integer.
- Represent integers in base `base` without leading zeros. Pad both operands with leading zeros to the same length.
- For each digit position from least significant to most significant, compute s = digit_x + digit_mask + carry_in, where carry_in is initially 0.
- A carry is generated at that position iff s >= base. The carry_out is 1 in that case and 0 otherwise.
- The carry_out of the most significant position counts as a carry.
- Count the number of positions where a carry is generated, including that final carry.
- Return the number of integers x in [lo, hi] whose addition produces exactly k carries.

Input size limits:
- 0 <= lo <= hi <= 10^18
- 0 <= mask <= 10^18
- 2 <= base <= 10
- 0 <= k <= 30
- A correct solution must handle the largest allowed sizes in about a second.

Worked example:
count_integers_with_k_carries_base_b(0, 15, 3, 10, 1) == 3
The qualifying integers are 7, 8, and 9.
'''

ENTRY = "count_integers_with_k_carries_base_b"


def brute(lo, hi, mask, base, k):
    def digits(n):
        if n == 0:
            return [0]
        ds = []
        while n:
            ds.append(n % base)
            n //= base
        return ds

    def count_carries(x):
        xd = digits(x)
        md = digits(mask)
        length = max(len(xd), len(md))
        carry = 0
        total = 0
        for i in range(length):
            a = xd[i] if i < len(xd) else 0
            b = md[i] if i < len(md) else 0
            s = a + b + carry
            if s >= base:
                total += 1
                carry = 1
            else:
                carry = 0
        return total

    if lo > hi:
        return 0
    count = 0
    for x in range(lo, hi + 1):
        if count_carries(x) == k:
            count += 1
    return count


def gen_small(rng):
    return [
        (0, 0, 0, 10, 0),
        (0, 0, 5, 10, 0),
        (0, 0, 5, 10, 1),
        (5, 5, 5, 10, 1),
        (0, 9, 1, 10, 0),
        (0, 9, 1, 10, 1),
        (0, 9, 1, 10, 2),
        (0, 15, 3, 10, 1),
        (0, 15, 3, 10, 0),
        (0, 15, 3, 10, 2),
        (0, 31, 7, 10, 0),
        (0, 31, 7, 10, 1),
        (0, 31, 7, 10, 2),
        (0, 31, 7, 10, 3),
        (0, 63, 63, 10, 0),
        (0, 63, 63, 10, 1),
        (0, 63, 63, 10, 2),
        (0, 63, 63, 10, 3),
        (0, 255, 255, 10, 0),
        (0, 255, 255, 10, 1),
        (0, 255, 255, 10, 2),
        (0, 255, 255, 10, 3),
        (0, 255, 255, 10, 4),
        (0, 255, 255, 10, 5),
        (10, 20, 5, 10, 0),
        (20, 10, 5, 10, 0),
        (0, 1, 1, 2, 1),
        (0, 3, 1, 2, 1),
        (0, 3, 1, 2, 2),
        (0, 7, 1, 2, 0),
        (0, 7, 1, 2, 1),
        (0, 7, 1, 2, 2),
        (0, 7, 1, 2, 3),
        (0, 15, 15, 10, 1),
        (0, 15, 15, 10, 2),
        (0, 7, 0, 2, 0),
    ]


def gen_large(rng):
    return [
        (0, 10 ** 18, rng.randrange(0, 10 ** 18 + 1), rng.choice([2, 3, 5, 8, 10]), rng.randrange(0, 31)),
        (10 ** 17, 10 ** 18, rng.randrange(0, 10 ** 18 + 1), rng.choice([2, 10]), rng.randrange(0, 31)),
        (0, 10 ** 18, rng.randrange(0, 10 ** 18 + 1), rng.choice([2, 10]), rng.randrange(0, 31)),
    ]
