import math

SPEC = '''
noncrossing_gcd_assignment_count(n, m, r)

Points 0, 1, ..., n-1 lie on a circle in cyclic order. A perfect matching pairs all points. A chord (i, j) is noncrossing with chord (k, l) iff exactly one of k and l lies on the clockwise arc from i to j, excluding the endpoints.

For a matched pair (i, j), let d = (j - i) mod n, so 1 <= d <= n - 1. Let g = gcd(d, n). The pair satisfies the residue condition iff g mod m == r.

Count all noncrossing perfect matchings in which every matched pair satisfies the residue condition.

Return a nonnegative integer.

Input limits:
- n is even, 0 <= n <= 40.
- m is an integer, 2 <= m <= 12.
- r is an integer, 0 <= r < m.
- The solution must handle the largest sizes in about one second.

Edge cases:
- n = 0: return 1.
- n = 2: return 1 if the single pair satisfies the condition, otherwise 0.

Worked example:
- noncrossing_gcd_assignment_count(4, 2, 1) == 2
'''

ENTRY = "noncrossing_gcd_assignment_count"


def brute(n, m, r):
    if n == 0:
        return 1
    if n % 2 != 0:
        return 0

    used = [False] * n
    pairs = []
    count = 0

    def in_open_arc(i, j, x):
        d = (j - i) % n
        return 0 < ((x - i) % n) < d

    def crosses(i, j, k, l):
        return in_open_arc(i, j, k) != in_open_arc(i, j, l)

    def all_noncrossing():
        for a in range(len(pairs)):
            for b in range(a + 1, len(pairs)):
                i, j = pairs[a]
                k, l = pairs[b]
                if crosses(i, j, k, l):
                    return False
        return True

    def rec():
        nonlocal count
        if len(pairs) == n // 2:
            ok = True
            for i, j in pairs:
                d = (j - i) % n
                if math.gcd(d, n) % m != r:
                    ok = False
                    break
            if ok and all_noncrossing():
                count += 1
            return
        i = next(idx for idx, u in enumerate(used) if not u)
        for j in range(i + 1, n):
            if used[j]:
                continue
            used[i] = used[j] = True
            pairs.append((i, j))
            rec()
            pairs.pop()
            used[i] = used[j] = False

    rec()
    return count


def gen_small(rng):
    tuples = []
    for n in [0, 2, 4, 6, 8]:
        for m in [2, 3, 5]:
            for r in range(m):
                tuples.append((n, m, r))
    return tuples[:30]


def gen_large(rng):
    return [(40, 2, 0), (40, 3, 2), (40, 12, 5)]
