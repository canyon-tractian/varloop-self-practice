import random
import itertools

SPEC = '''
binary_counter_carry_quota_rank(n, lo, hi, q) -> int

Task:
  Consider all n-digit decimal integers x whose every digit d satisfies
  lo <= d <= hi, and whose most significant digit is nonzero.
  For such an x, let t be the length of the suffix of 9s in x (0 <= t <= n).
  Adding 1 to x in base 10 produces exactly t carries, including the final
  carry out when x is all 9s.

  For r in 0..n, define C(r) as the number of valid x whose addition to 1
  produces at most r carries.
  Let D be the sorted list of distinct values C(0), C(1), ..., C(n).
  Return the 1-based lexicographic rank of C(q) in D.
  If there are no valid numbers, D == [0] and the return value is 1.

Input limits:
  1 <= n <= 200
  0 <= lo <= hi <= 9
  0 <= q <= n
  The solution must handle the largest inputs in about a second.

Worked example:
  binary_counter_carry_quota_rank(2, 0, 9, 1)
  Valid numbers are 10..99. C(0)=81, C(1)=89, C(2)=90, so D=[81,89,90].
  C(1)=89, whose 1-based rank in D is 2. Return 2.
'''

ENTRY = "binary_counter_carry_quota_rank"


def brute(n, lo, hi, q):
    def carries(x):
        s = str(x)
        t = 0
        for ch in reversed(s):
            if ch == "9":
                t += 1
            else:
                break
        return t

    nums = []
    for digits in itertools.product(range(lo, hi + 1), repeat=n):
        if digits[0] == 0:
            continue
        nums.append(int("".join(str(d) for d in digits)))

    counts = []
    for r in range(n + 1):
        counts.append(sum(1 for x in nums if carries(x) <= r))

    distinct = sorted(set(counts))
    return distinct.index(counts[q]) + 1


def gen_small(rng):
    tuples = [
        (1, 0, 9, 0), (1, 0, 9, 1), (1, 9, 9, 0), (1, 9, 9, 1), (1, 0, 0, 0),
        (2, 0, 9, 0), (2, 0, 9, 1), (2, 0, 9, 2), (2, 9, 9, 0), (2, 9, 9, 1),
        (2, 9, 9, 2), (2, 0, 0, 0), (2, 1, 1, 0), (2, 1, 1, 1), (2, 1, 1, 2),
        (3, 0, 9, 0), (3, 0, 9, 1), (3, 0, 9, 2), (3, 0, 9, 3), (3, 9, 9, 0),
        (3, 9, 9, 1), (3, 9, 9, 2), (3, 9, 9, 3), (3, 5, 5, 1), (4, 0, 9, 0),
        (4, 0, 9, 4), (4, 8, 9, 2), (4, 0, 8, 3), (4, 1, 9, 3), (4, 2, 7, 1),
    ]
    for _ in range(12):
        n = rng.randint(1, 3)
        lo = rng.randint(0, 9)
        hi = rng.randint(lo, 9)
        q = rng.randint(0, n)
        tuples.append((n, lo, hi, q))
    return tuples


def gen_large(rng):
    return [
        (200, 0, 9, 0),
        (200, 1, 9, 100),
        (200, 9, 9, 200),
    ]
