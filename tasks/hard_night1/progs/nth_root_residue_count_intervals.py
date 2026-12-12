import math

SPEC = '''
nth_root_residue_count_intervals(n, q, bound, intervals)

Count, for many interval-query boundaries, how many integers x in [1, bound] have exactly n distinct prime-power residues.

Definitions:
- v_p(x) is the exponent of prime p in the prime factorization of x.
- For x >= 1, define R(x) = { pow(p, v_p(x), q) : p is prime and p divides x }.
- For x = 1, R(x) is empty.
- The residue count of x is |R(x)|, the number of distinct residues modulo q.

Return value:
- A list of integers, one per interval in `intervals`, in the same order.
- For interval `[lo, hi]`, the returned value is the number of integers x with lo <= x <= hi and |R(x)| == n.

Input rules:
- n is an integer with 1 <= n <= 7.
- q is an integer with 2 <= q <= 64.
- bound is an integer with 1 <= bound <= 2_000_000.
- intervals is a list of [lo, hi] pairs with 1 <= lo <= hi <= bound.
- intervals has length 0 to 200.
- The solution must handle the largest sizes in about a second.

Worked example:
nth_root_residue_count_intervals(1, 3, 10, [[1, 10], [6, 10]]) == [8, 4]

For x = 1..10 and q = 3, the residue counts are:
x:    1 2 3 4 5 6 7 8 9 10
|R(x)|: 0 1 1 1 1 2 1 1 1 1
Thus exactly 8 integers in [1, 10] have count 1, and exactly 4 integers in [6, 10] have count 1.
'''

ENTRY = "nth_root_residue_count_intervals"


def brute(n, q, bound, intervals):
    def residue_count(x):
        if x == 1:
            return 0
        y = x
        residues = set()
        p = 2
        while p * p <= y:
            if y % p == 0:
                e = 0
                while y % p == 0:
                    y //= p
                    e += 1
                residues.add(pow(p, e, q))
            p += 1
        if y > 1:
            residues.add(pow(y, 1, q))
        return len(residues)

    prefix = [0] * (bound + 1)
    for x in range(1, bound + 1):
        prefix[x] = prefix[x - 1] + (1 if residue_count(x) == n else 0)

    answer = []
    for interval in intervals:
        lo, hi = interval
        answer.append(prefix[hi] - prefix[lo - 1])
    return answer


def gen_small(rng):
    cases = [
        (1, 2, 1, [[1, 1]]),
        (1, 2, 2, [[1, 2]]),
        (1, 2, 3, [[1, 3]]),
        (1, 2, 4, [[1, 4]]),
        (2, 2, 6, [[1, 6]]),
        (1, 3, 10, [[1, 10], [6, 10]]),
        (1, 3, 10, []),
        (1, 3, 10, [[5, 5]]),
        (1, 3, 10, [[1, 1], [2, 2], [3, 3]]),
        (1, 3, 10, [[1, 1], [1, 1]]),
        (2, 3, 6, [[1, 6]]),
        (1, 2, 8, [[1, 8]]),
        (1, 5, 20, [[1, 20]]),
        (3, 4, 12, [[1, 12]]),
        (1, 4, 16, [[1, 16]]),
        (2, 5, 30, [[1, 30]]),
        (1, 6, 12, [[1, 12]]),
        (2, 3, 12, [[1, 12]]),
        (1, 7, 14, [[1, 14]]),
        (3, 2, 8, [[1, 8]]),
        (1, 2, 2, [[1, 1], [2, 2]]),
        (1, 3, 9, [[1, 9]]),
        (2, 4, 10, [[1, 10]]),
        (1, 3, 1, [[1, 1]]),
        (1, 2, 10, [[1, 10]]),
        (5, 3, 10, [[1, 10]]),
    ]
    while len(cases) < 30:
        bound = rng.randint(1, 24)
        n = rng.randint(1, 3)
        q = rng.randint(2, 5)
        intervals = []
        for _ in range(rng.randint(0, 3)):
            lo = rng.randint(1, bound)
            hi = rng.randint(lo, bound)
            intervals.append([lo, hi])
        cases.append((n, q, bound, intervals))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 7
        q = 64
        bound = 2_000_000
        intervals = []
        for _ in range(200):
            lo = rng.randint(1, bound)
            hi = rng.randint(lo, bound)
            intervals.append([lo, hi])
        cases.append((n, q, bound, intervals))
    return cases
