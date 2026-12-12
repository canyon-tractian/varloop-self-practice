import math

SPEC = '''
offline_gcd_interval_pair_count(a, T, D):
  a is a list of n positive integers, 0 <= n <= 1800, 1 <= a[i] <= 10^9.
  T and D are nonnegative integers <= 10^9.
  For an ordered pair (i, j), 0 <= i, j < n, consider the cyclic segment
  S(i, j) = a[i], a[(i+1) mod n], ..., a[j], inclusive, of length 1..n.
  Let g(i, j) be the gcd of the elements of S(i, j).
  Let r(j) = gcd(a[j]) = a[j].
  Let diff(i, j) = abs(g(i, j) - r(j)).
  Return the number of ordered pairs (i, j) such that diff(i, j) == D and diff(i, j) <= T.
  If D > T, return 0.
  The solution must handle n = 1800, values up to 10^9, and T, D up to 10^9 in about a second.

Worked example:
  a = [6, 10, 15], T = 5, D = 5
  The only qualifying ordered pair is (1, 0): the cyclic segment is [10, 15, 6],
  g = 1, r = a[0] = 6, diff = 5.
  Return 1.
'''

ENTRY = "offline_gcd_interval_pair_count"

def brute(a, T, D):
    n = len(a)
    if D > T:
        return 0
    total = 0
    for i in range(n):
        for j in range(n):
            g = 0
            for k in range(n):
                idx = (i + k) % n
                val = a[idx]
                g = val if g == 0 else math.gcd(g, val)
                if idx == j:
                    break
            r = a[j]
            diff = abs(g - r)
            if diff == D and diff <= T:
                total += 1
    return total

def gen_small(rng):
    tuples = [
        ([], 0, 0),
        ([], 10, 3),
        ([5], 0, 0),
        ([5], 0, 1),
        ([5], 5, 0),
        ([5], 5, 5),
        ([1, 1, 1], 0, 0),
        ([1, 1, 1], 0, 1),
        ([2, 4, 6], 0, 0),
        ([7, 7, 7], 3, 0),
        ([10 ** 9], 10 ** 9, 0),
        ([10 ** 9], 0, 0),
        ([6, 10, 15], 5, 5),
        ([6, 10, 15], 5, 1),
        ([12, 18, 24], 6, 6),
        ([9, 15, 21], 3, 3),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 5)
        a = [rng.randint(1, 20) for _ in range(n)]
        T = rng.randint(0, 12)
        D = rng.randint(0, T)
        tuples.append((a, T, D))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 1800
        a = [rng.randint(1, 10 ** 9) for _ in range(n)]
        T = rng.randint(0, 100)
        D = rng.randint(0, T)
        tuples.append((a, T, D))
    return tuples
