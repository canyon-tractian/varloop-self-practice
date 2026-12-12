import math
import random

SPEC = '''
divide_and_conquer_gcd_sequence_count(a, b, target)

You are given two integer sequences a and b of the same length n and a positive integer target t. All values in a and b are positive integers.

Consider every ordered pair (a[i], b[j]) with 0 <= i, j < n. Count how many such pairs satisfy gcd(a[i], b[j]) == t.

Return a single integer: the number of ordered pairs (i, j) satisfying the condition.

Rules:
- a and b have the same length.
- Every value in a and b is a positive integer.
- target is a positive integer.
- The function must not mutate a or b.
- Return only the count as a Python int.

Input size limits:
- 0 <= n <= 50000.
- Every value in a and b is at most 1000.
- target is at most 1000.
- A solution must handle the largest sizes in about a second.

Worked example:
divide_and_conquer_gcd_sequence_count([2, 4], [2, 4], 2)
The pairs are (2, 2), (2, 4), (4, 2), (4, 4). Their gcds are 2, 2, 2, 4. Three pairs have gcd 2, so the return value is 3.
'''

ENTRY = "divide_and_conquer_gcd_sequence_count"


def brute(a, b, target):
    count = 0
    for x in a:
        for y in b:
            if math.gcd(x, y) == target:
                count += 1
    return count


def gen_small(rng):
    cases = [
        ([], [], 1),
        ([5], [5], 5),
        ([5], [5], 1),
        ([1], [1], 1),
        ([1000], [1000], 1000),
        ([1000], [999], 1),
        ([6, 10], [15, 21], 1),
        ([6, 10], [15, 21], 2),
        ([12, 18], [24, 30], 6),
        ([7, 7, 7], [7, 7, 7], 7),
        ([7, 7, 7], [7, 7, 7], 1),
        ([2, 4, 8], [2, 4, 8], 2),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        a = [rng.randint(1, 12) for _ in range(n)]
        b = [rng.randint(1, 12) for _ in range(n)]
        target = rng.randint(1, 12)
        cases.append((a, b, target))
    return cases


def gen_large(rng):
    cases = []
    for target in (1, 2, 5):
        a = [rng.randint(1, 1000) for _ in range(50000)]
        b = [rng.randint(1, 1000) for _ in range(50000)]
        cases.append((a, b, target))
    return cases
