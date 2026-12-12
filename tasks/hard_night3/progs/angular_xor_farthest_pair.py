import math
import random

SPEC = '''
angular_xor_farthest_pair(n, threshold)

Points are the n vertices of a regular n-gon on the unit circle centered at the origin,
indexed 0, 1, ..., n-1 counterclockwise. For two distinct indices i and j, the Euclidean
distance between their points is 2*sin(pi*d/n), where d is the circular index distance
d = min(abs(i-j), n-abs(i-j)).

Choose an unordered pair of distinct indices that maximizes this distance subject to the
bitwise XOR of the indices satisfying (i ^ j) > threshold.

Return the maximum distance as a Python float. If no such pair exists, return None.
Ties in distance are fine; only the distance value is returned.

Limits: 2 <= n <= 200000, 0 <= threshold <= 10^9. The solution must handle the largest
sizes in about one second.

Worked example: angular_xor_farthest_pair(8, 4) returns approximately
1.8477590650225735. The antipodal distance 2 is unavailable because every distance-4 pair
has XOR 4, not > 4; a distance-3 pair with XOR 5 or 7 exists, giving 2*sin(3*pi/8).
'''

ENTRY = "angular_xor_farthest_pair"


def brute(n, threshold):
    best = None
    for i in range(n):
        for j in range(i + 1, n):
            if (i ^ j) <= threshold:
                continue
            d = abs(i - j)
            d = min(d, n - d)
            dist = 2.0 * math.sin(math.pi * d / n)
            if best is None or dist > best:
                best = dist
    return best


def gen_small(rng):
    return [
        (2, 0), (2, 1), (2, 100),
        (3, 0), (3, 1), (3, 3),
        (4, 0), (4, 3), (4, 4), (4, 7),
        (5, 0), (5, 1), (5, 4), (5, 5), (5, 7),
        (6, 0), (6, 2), (6, 3), (6, 5), (6, 7),
        (7, 0), (7, 3), (7, 4), (7, 6),
        (8, 4), (8, 7),
        (9, 0), (9, 5),
        (10, 0), (10, 9),
        (12, 8),
    ]


def gen_large(rng):
    return [
        (200000, 0),
        (200000, 100000),
        (200000, 300000),
    ]
