import itertools

SPEC = '''
modular_digit_dp_automaton_count(n, k, m, r, max_run) -> int

Count strings of length exactly n over the alphabet {0, 1, ..., k-1} such that:
1. The sum of the digit values is congruent to r modulo m: (sum(digits) % m) == r.
2. No run of identical digits has length greater than max_run.

The empty string has length 0 and satisfies the run-length constraint; it satisfies the residue constraint only when r == 0.

Input limits:
- 0 <= n <= 10^18
- 1 <= k <= 10
- 1 <= m <= 64
- 0 <= r < m
- 1 <= max_run <= 5

The solution must handle the largest sizes in about one second.

Worked example:
modular_digit_dp_automaton_count(2, 2, 2, 0, 1) == 2
The valid strings are "01" and "10": both have digit sum 1 mod 2? No, both have sum 1, so the residue condition would fail; the valid strings for r=0 are "00" and "11" only if max_run allows it. With max_run=1, "00" and "11" are invalid, so the answer is 0. For r=1 and max_run=1, the answer is 2.
'''

ENTRY = "modular_digit_dp_automaton_count"

def brute(n, k, m, r, max_run):
    if n == 0:
        return 1 if r == 0 else 0
    total = 0
    for tup in itertools.product(range(k), repeat=n):
        if sum(tup) % m != r:
            continue
        run = 1
        ok = True
        for i in range(1, n):
            if tup[i] == tup[i - 1]:
                run += 1
                if run > max_run:
                    ok = False
                    break
            else:
                run = 1
        if ok:
            total += 1
    return total

def gen_small(rng):
    return [
        (0, 2, 2, 0, 1),
        (0, 2, 2, 1, 1),
        (0, 1, 1, 0, 1),
        (1, 2, 2, 0, 1),
        (1, 2, 2, 1, 1),
        (1, 3, 3, 2, 1),
        (1, 2, 2, 0, 5),
        (2, 2, 2, 0, 1),
        (2, 2, 2, 1, 1),
        (2, 3, 2, 0, 2),
        (2, 3, 2, 1, 1),
        (3, 2, 2, 0, 1),
        (3, 2, 2, 1, 2),
        (3, 3, 3, 0, 1),
        (3, 3, 3, 1, 2),
        (4, 2, 2, 0, 2),
        (4, 2, 2, 1, 2),
        (4, 3, 3, 0, 2),
        (4, 3, 3, 2, 1),
        (5, 2, 3, 0, 2),
        (5, 3, 2, 1, 2),
        (6, 2, 2, 0, 3),
        (6, 3, 3, 1, 2),
        (5, 2, 2, 1, 1),
        (4, 2, 3, 2, 1),
        (3, 2, 3, 2, 1),
        (2, 2, 3, 2, 1),
        (1, 2, 3, 2, 1),
        (5, 2, 2, 0, 1),
        (6, 2, 3, 2, 2),
    ]

def gen_large(rng):
    return [
        (10 ** 18, 10, 7, 3, 3),
        (10 ** 18, 2, 5, 4, 2),
        (10 ** 18, 10, 64, 17, 4),
    ]
