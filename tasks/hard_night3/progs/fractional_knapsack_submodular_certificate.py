import random
from fractions import Fraction

SPEC = '''
fractional_knapsack_submodular_certificate

Signature:
    fractional_knapsack_submodular_certificate(intervals, budget, x, tau)

Return True if the given certificate is valid for the greedy fractional
submodular knapsack problem over interval candidates, otherwise False.

Input:
    intervals: list of tuples (l, r, w, v). l and r are integers with
        0 <= l < r <= 10^9. w is an integer with 1 <= w <= 10^6.
        v is an integer with 0 <= v <= 10^6.
    budget: integer 0 <= budget <= 10^12.
    x: list of floats, one per interval, with 0 <= x[i] <= 1.
    tau: float.

Overlap of intervals i and j is:
    overlap(i, j) = max(0, min(r_i, r_j) - max(l_i, l_j)).

For a fractional assignment y, the marginal value of interval i is:
    marginal(i, y) = v_i - sum_{j != i} overlap(i, j) * y[j].

The greedy fractional submodular knapsack process is:
    start with y[i] = 0 for all i and used = 0.
    repeat:
        compute marginal(i, y) and ratio(i, y) = marginal(i, y) / w_i
            for every i with y[i] < 1;
        if every y[i] == 1, stop with tau_greedy = 0;
        choose i with maximal ratio(i, y), breaking ties by smaller index;
        if that maximal ratio <= 0, stop with tau_greedy equal to it;
        let delta = min(1 - y[i], (budget - used) / w_i);
        if delta <= 0, stop with tau_greedy equal to ratio(i, y);
        set y[i] += delta and used += w_i * delta;
        if used == budget, stop with tau_greedy equal to ratio(i, y).

The certificate (x, tau) is valid exactly when x equals the final y and
tau equals the final tau_greedy. Comparisons use exact rational arithmetic
after converting floats through Fraction(str(value)).

Limits:
    0 <= len(intervals) <= 1500.
    The solution must handle the largest inputs in about one second.

Worked example:
    intervals = [(0, 10, 2, 7)]
    budget = 1
    x = [0.5]
    tau = 3.5
    Output: True
    Reason: ratio = 7 / 2 = 3.5, so the greedy process takes 1/2 of the
    interval, uses the whole budget, and stops with tau = 3.5.
'''

ENTRY = "fractional_knapsack_submodular_certificate"


def brute(intervals, budget, x, tau):
    def to_frac(value):
        if isinstance(value, bool):
            raise ValueError("boolean is not a number")
        if isinstance(value, float):
            return Fraction(str(value))
        return Fraction(value)

    def overlap(a, b):
        l1, r1, _, _ = a
        l2, r2, _, _ = b
        return max(0, min(r1, r2) - max(l1, l2))

    n = len(intervals)
    if len(x) != n:
        return False
    try:
        xs = [to_frac(v) for v in x]
        tau_given = to_frac(tau)
        budget_f = to_frac(budget)
    except Exception:
        return False
    if any(v < 0 or v > 1 for v in xs):
        return False

    y = [Fraction(0) for _ in range(n)]
    used = Fraction(0)
    tau_greedy = None

    while True:
        marginals = []
        for i in range(n):
            total = Fraction(0)
            for j in range(n):
                if i == j:
                    continue
                total += Fraction(overlap(intervals[i], intervals[j])) * y[j]
            marginals.append(Fraction(intervals[i][3]) - total)

        ratios = [marginals[i] / Fraction(intervals[i][2]) for i in range(n)]

        if all(y[i] == 1 for i in range(n)):
            tau_greedy = Fraction(0)
            break

        best = -1
        best_ratio = None
        for i in range(n):
            if y[i] == 1:
                continue
            if best_ratio is None or ratios[i] > best_ratio:
                best_ratio = ratios[i]
                best = i

        if best == -1:
            tau_greedy = Fraction(0)
            break
        if best_ratio <= 0:
            tau_greedy = best_ratio
            break

        w = Fraction(intervals[best][2])
        delta = min(Fraction(1) - y[best], (budget_f - used) / w)
        if delta <= 0:
            tau_greedy = best_ratio
            break

        y[best] += delta
        used += w * delta
        if used == budget_f:
            tau_greedy = best_ratio
            break

    return xs == y and tau_given == tau_greedy


def gen_small(rng):
    cases = [
        ([], 0, [], 0.0),
        ([], 10, [], 0.0),
        ([(0, 1, 2, 5)], 1, [0.5], 2.5),
        ([(0, 1, 2, 5)], 10, [1.0], 0.0),
        ([(0, 1, 2, 5)], 1, [0.5], 3.0),
        ([(0, 1, 1, 2), (2, 3, 1, 2)], 1, [1.0, 0.0], 2.0),
        ([(0, 1, 1, 2), (2, 3, 1, 2)], 1, [0.0, 1.0], 2.0),
        ([(0, 2, 1, 0), (1, 3, 1, 0)], 5, [0.0, 0.0], 0.0),
        ([(0, 2, 1, 0), (1, 3, 1, 0)], 5, [1.0, 1.0], 0.0),
        ([(0, 1, 1, 1), (0, 1, 1, 1)], 1, [0.5, 0.5], 1.0),
    ]

    for _ in range(18):
        n = rng.randint(0, 4)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 5)
            r = l + rng.randint(1, 3)
            w = rng.randint(1, 3)
            v = rng.randint(0, 5)
            intervals.append((l, r, w, v))
        budget = rng.randint(0, 5)
        x = [rng.random() for _ in range(n)]
        tau = rng.random() * 3.0
        cases.append((intervals, budget, x, tau))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1500
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 1000)
            r = l + rng.randint(1, 50)
            w = rng.randint(1, 10)
            v = rng.randint(0, 100)
            intervals.append((l, r, w, v))
        budget = rng.randint(10 ** 6, 10 ** 7)
        x = [0.0] * n
        tau = 0.0
        cases.append((intervals, budget, x, tau))
    return cases
