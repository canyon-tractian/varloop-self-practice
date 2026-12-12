import math
import random

SPEC = '''
grid_dominance_constant_xor(points, target)

points is a list of n distinct [x, y] integer pairs. target is a nonnegative integer.
Return the number of unordered pairs {p, q} of distinct points such that all of the following hold:
1. p and q are coprime points: gcd(x_p, y_p) == 1 and gcd(x_q, y_q) == 1. Here gcd(0, 0) == 0 and gcd(0, k) == k.
2. p and q have constant xor: (x_p XOR y_p) == target and (x_q XOR y_q) == target.
3. p and q are corner-dominated: one point strictly dominates the other in both coordinates, i.e. either (x_p > x_q and y_p > y_q) or (x_q > x_p and y_q > y_p).

Input size limits: 0 <= n <= 20000, 0 <= x, y <= 2000000, 0 <= target <= 2000000. The solution must handle the largest sizes in about one second.

Worked example:
points = [[1, 2], [5, 6], [3, 1]]
target = 3
- [1, 2]: gcd(1, 2) = 1, 1 XOR 2 = 3.
- [5, 6]: gcd(5, 6) = 1, 5 XOR 6 = 3.
- [3, 1]: 3 XOR 1 = 2, so it is not eligible.
The only eligible pair is {[1, 2], [5, 6]}, and [1, 2] strictly dominates [5, 6] in both coordinates. Return 1.
'''

ENTRY = "grid_dominance_constant_xor"


def brute(points, target):
    pts = [(int(p[0]), int(p[1])) for p in points]
    count = 0
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            p = pts[i]
            q = pts[j]
            if (p[0] ^ p[1]) != target or (q[0] ^ q[1]) != target:
                continue
            if math.gcd(p[0], p[1]) != 1 or math.gcd(q[0], q[1]) != 1:
                continue
            if (p[0] > q[0] and p[1] > q[1]) or (q[0] > p[0] and q[1] > p[1]):
                count += 1
    return count


def gen_small(rng):
    cases = [
        ([], 0),
        ([], 999999),
        ([[0, 0]], 0),
        ([[1, 1]], 0),
        ([[1, 1], [2, 2]], 0),
        ([[1, 2], [5, 6]], 3),
        ([[1, 2], [2, 1]], 3),
        ([[2, 4], [6, 10]], 6),
        ([[0, 1], [1, 0]], 1),
        ([[0, 2], [2, 0]], 2),
        ([[3, 5], [5, 3]], 6),
        ([[1, 6], [7, 1]], 7),
        ([[4, 1], [1, 4]], 5),
        ([[2, 7], [5, 5]], 5),
        ([[6, 3], [3, 6]], 5),
    ]
    for _ in range(30):
        n = rng.randint(0, 5)
        pts = []
        seen = set()
        while len(pts) < n:
            p = (rng.randint(0, 4), rng.randint(0, 4))
            if p not in seen:
                seen.add(p)
                pts.append([p[0], p[1]])
        cases.append((pts, rng.randint(0, 7)))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        target = rng.randint(1, 999999)
        pts = []
        seen = set()
        attempts = 0
        while len(pts) < 20000 and attempts < 300000:
            attempts += 1
            x = rng.randint(0, 999999)
            y = x ^ target
            if y > 2000000:
                continue
            if math.gcd(x, y) != 1:
                continue
            p = (x, y)
            if p in seen:
                continue
            seen.add(p)
            pts.append([x, y])
        cases.append((pts, target))
    return cases
