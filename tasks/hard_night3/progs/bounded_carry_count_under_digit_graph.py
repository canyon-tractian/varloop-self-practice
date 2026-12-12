import itertools
import random

SPEC = '''
bounded_carry_count_under_digit_graph(digits, target) -> int

You are given a list `digits` of n decimal digits (each 0-9), processed from least significant to most significant, and a target bit `target` (0 or 1).

Carry limits alternate by position: limit(i) = 1 if i is even, otherwise 0. The initial carry c_0 is 0. For i = 0, ..., n-1:
- the incoming carry c_i must satisfy 0 <= c_i <= limit(i);
- you choose a local carry bit r_i in {0, 1};
- s_i = digits[i] + c_i + r_i;
- the outgoing carry is c_{i+1} = floor(s_i / 10);
- c_{i+1} must satisfy 0 <= c_{i+1} <= limit(i+1).

After processing all digits, the xor of the chosen r_i values must equal `target`.

Return the number of valid carry paths, i.e. the number of r_0, ..., r_{n-1} sequences satisfying all constraints and the endpoint xor condition.

Input limits: 0 <= n <= 5000, each digit 0-9, target 0 or 1. The answer may be large and must be returned as a Python integer. The solution must handle the largest n in about one second.

Worked example:
bounded_carry_count_under_digit_graph([5, 7], 1) == 2
'''

ENTRY = "bounded_carry_count_under_digit_graph"


def brute(digits, target):
    n = len(digits)
    count = 0
    for r in itertools.product([0, 1], repeat=n):
        c = 0
        xor = 0
        ok = True
        for i in range(n):
            if c > (1 if i % 2 == 0 else 0):
                ok = False
                break
            s = digits[i] + c + r[i]
            c_next = s // 10
            if c_next > (1 if (i + 1) % 2 == 0 else 0):
                ok = False
                break
            c = c_next
            xor ^= r[i]
        if ok and xor == target:
            count += 1
    return count


def gen_small(rng):
    cases = [
        ([], 0), ([], 1),
        ([0], 0), ([0], 1),
        ([9], 0), ([9], 1),
        ([9, 9], 0), ([9, 9], 1),
        ([0, 9], 0), ([0, 9], 1),
        ([5, 7], 1), ([5, 7], 0),
        ([9, 0], 0), ([9, 0], 1),
        ([1, 2, 3], 0), ([1, 2, 3], 1),
        ([9, 9, 9], 0), ([9, 9, 9], 1),
        ([0, 0, 0, 0], 0), ([0, 0, 0, 0], 1),
        ([9, 0, 9, 0], 0), ([9, 0, 9, 0], 1),
        ([5, 5, 5, 5, 5], 0), ([5, 5, 5, 5, 5], 1),
        ([7, 7, 7, 7, 7, 7], 0), ([7, 7, 7, 7, 7, 7], 1),
    ]
    for _ in range(20):
        n = rng.randint(0, 5)
        digits = [rng.randint(0, 9) for _ in range(n)]
        cases.append((digits, rng.randint(0, 1)))
    return cases


def gen_large(rng):
    n = 5000
    return [
        ([9] * n, 0),
        ([0] * n, 1),
        ([i % 10 for i in range(n)], 1),
    ]
