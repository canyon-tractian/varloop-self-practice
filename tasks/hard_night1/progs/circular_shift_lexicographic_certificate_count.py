SPEC = '''
circular_shift_lexicographic_certificate_count(a, b, p)

You are given two cyclic integer arrays a and b of the same length n, and an integer prefix index p.

For each cyclic shift s in [0, n), define the rotated array r_s by r_s[j] = a[(s + j) % n] for j in [0, n). Compare r_s with b element by element from j = 0 upward. The first mismatch certificate c(s) is the smallest j in [0, n) such that r_s[j] != b[j]. If r_s equals b everywhere, set c(s) = n.

Return the number of shifts s in [0, n) for which c(s) < p.

Rules:
- n >= 1.
- 0 <= p <= n.
- Array values are integers with absolute value at most 1,000,000,000.
- Indices are modulo n.
- The solution must handle n up to 200,000 in about one second.

Worked example:
a = [1, 2, 3]
b = [2, 3, 1]
p = 2

Shift s = 0: r_s = [1, 2, 3], first mismatch at j = 0, so c(0) = 0 < 2.
Shift s = 1: r_s = [2, 3, 1], no mismatch, so c(1) = 3, not < 2.
Shift s = 2: r_s = [3, 1, 2], first mismatch at j = 0, so c(2) = 0 < 2.

Return 2.
'''

ENTRY = "circular_shift_lexicographic_certificate_count"

def brute(a, b, p):
    n = len(a)
    count = 0
    for s in range(n):
        cert = n
        for j in range(n):
            if a[(s + j) % n] != b[j]:
                cert = j
                break
        if cert < p:
            count += 1
    return count

def gen_small(rng):
    return [
        ([5], [5], 0),
        ([5], [5], 1),
        ([5], [6], 0),
        ([5], [6], 1),
        ([1, 2, 3], [2, 3, 1], 2),
        ([1, 2, 3], [2, 3, 1], 0),
        ([1, 2, 3], [2, 3, 1], 3),
        ([7, 7, 7], [7, 7, 7], 2),
        ([7, 7, 7], [7, 7, 8], 3),
        ([1, 2, 3], [1, 2, 3], 1),
        ([1, 2, 3], [2, 1, 3], 1),
        ([-5, -5, 3], [-5, 3, -5], 2),
        ([0, 0, 0, 0], [0, 0, 0, 1], 4),
        ([0, 0, 0, 0], [0, 0, 0, 1], 3),
        ([9, 8, 7, 6], [9, 8, 7, 6], 4),
        ([9, 8, 7, 6], [9, 8, 7, 5], 4),
        ([1, 1, 2], [2, 1, 1], 1),
        ([1, 1, 2], [2, 1, 1], 2),
        ([1, 1, 2], [2, 1, 1], 3),
        ([4, 4, 4, 4, 4], [4, 4, 4, 4, 4], 5),
        ([4, 4, 4, 4, 4], [4, 4, 4, 4, 5], 5),
        ([4, 4, 4, 4, 4], [4, 4, 4, 4, 5], 4),
        ([1000000000, -1000000000, 5], [-1000000000, 1000000000, 5], 2),
        ([-1000000000, -1000000000, -1000000000], [-1000000000, -1000000000, -1000000000], 3),
        ([3, 1, 2], [3, 1, 2], 2),
        ([3, 1, 2], [3, 2, 1], 2),
        ([5, 6, 5, 6], [5, 6, 5, 6], 2),
        ([5, 6, 5, 6], [5, 6, 5, 7], 4),
        ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1], 3),
        ([2, 2, 1, 2, 2], [2, 1, 2, 2, 2], 5),
    ]

def gen_large(rng):
    n = 200000
    cases = []
    for _ in range(3):
        a = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
        b = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
        p = rng.randint(0, n)
        cases.append((a, b, p))
    return cases
