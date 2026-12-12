import random
import itertools
from fractions import Fraction

SPEC = '''
fractional_packing_with_overlap_penalty(intervals, capacity)

Return a tuple (objective, weights).

intervals is a list of n tuples (s, e, w, l), where s < e are integer coordinates,
w is a nonnegative integer weight, and l is a nonnegative integer label.
Each interval represents the half-open segment [s, e).
Choose fractional weights x_i in {0, 1/2, 1} for each interval.

Capacity rule: for every elementary segment between consecutive distinct endpoints,
the sum of x_i over intervals covering that segment must be at most capacity.

Overlap penalty: for i < j, let overlap(i, j) = max(0, min(e_i, e_j) - max(s_i, s_j)).
If the intervals overlap, the pair contributes xor(l_i, l_j) * overlap(i, j) * x_i * x_j
to the objective penalty.

Objective: maximize sum_i w_i * x_i - sum_{i<j} xor(l_i, l_j) * overlap(i, j) * x_i * x_j.

Tie-breaking: among all feasible assignments with maximal objective, choose the
lexicographically smallest tuple of weights, with 0 before 1/2 before 1.
Return objective as a float and weights as a list of floats.

Input limits: n <= 20 in large tests; small tests have n <= 5. Coordinates are
nonnegative integers up to 1000, labels are nonnegative integers up to 2^16 - 1,
weights are nonnegative integers up to 1000, and capacity is a nonnegative integer.
A good solution must handle n = 20 in about one second.

Worked example:
intervals = [(0, 10, 5, 1), (5, 15, 5, 2)], capacity = 1
returns (5.0, [0.0, 1.0])
'''

ENTRY = "fractional_packing_with_overlap_penalty"


def brute(intervals, capacity):
    intervals = list(intervals)
    if not intervals:
        return (0.0, [])

    cap = Fraction(capacity)
    endpoints = sorted({p for iv in intervals for p in (iv[0], iv[1])})
    segments = list(zip(endpoints, endpoints[1:]))

    def feasible(xs):
        for a, b in segments:
            total = sum(xs[i] for i, iv in enumerate(intervals)
                        if iv[0] <= a and iv[1] >= b)
            if total > cap:
                return False
        return True

    def objective(xs):
        obj = sum(Fraction(iv[2]) * xs[i] for i, iv in enumerate(intervals))
        for i in range(len(intervals)):
            for j in range(i + 1, len(intervals)):
                s_i, e_i, _, l_i = intervals[i]
                s_j, e_j, _, l_j = intervals[j]
                ov = min(e_i, e_j) - max(s_i, s_j)
                if ov > 0:
                    obj -= Fraction(l_i ^ l_j) * Fraction(ov) * xs[i] * xs[j]
        return obj

    best_obj = None
    best_xs = None
    for xs in itertools.product([Fraction(0), Fraction(1, 2), Fraction(1)], repeat=len(intervals)):
        if not feasible(xs):
            continue
        obj = objective(xs)
        if best_obj is None or obj > best_obj:
            best_obj = obj
            best_xs = xs
    return (float(best_obj), [float(x) for x in best_xs])


def gen_small(rng):
    cases = [
        ([], 0),
        ([], 3),
        ([(0, 1, 0, 0)], 0),
        ([(0, 10, 10, 0)], 1),
        ([(0, 10, 10, 0)], 0),
        ([(0, 10, 10, 7)], 1),
        ([(0, 10, 5, 1), (5, 15, 5, 2)], 1),
        ([(0, 10, 5, 1), (5, 15, 5, 2)], 2),
        ([(0, 10, 5, 1), (0, 10, 5, 1)], 1),
        ([(0, 10, 5, 1), (0, 10, 5, 1)], 2),
        ([(0, 4, 3, 3), (2, 6, 4, 5), (4, 8, 2, 6)], 1),
        ([(0, 2, 1, 1), (1, 3, 1, 2), (2, 4, 1, 3)], 2),
        ([(0, 100, 100, 65535)], 1),
        ([(0, 100, 0, 65535), (0, 100, 0, 65534)], 1),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 5)
        intervals = []
        for _ in range(n):
            s = rng.randint(0, 6)
            e = s + rng.randint(1, 4)
            w = rng.randint(0, 9)
            l = rng.randint(0, 15)
            intervals.append((s, e, w, l))
        cases.append((intervals, rng.randint(0, 2)))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20
        intervals = []
        for _ in range(n):
            s = rng.randint(0, 80)
            e = s + rng.randint(1, 20)
            w = rng.randint(0, 100)
            l = rng.randint(0, 65535)
            intervals.append((s, e, w, l))
        cases.append((intervals, rng.randint(1, 2)))
    return cases
