import itertools

SPEC = '''
Task: running_balance_window_constraints(a, k, lo, hi)

You are given a list `a` of n integers, an integer window size `k`, and inclusive integer limits `lo` and `hi`. Window i (0-based) covers indices i, i+1, ..., i+k-1 and has weighted sum
    S_i = sum_{p=1}^{k} a[i+p-1] * p.
Window i is admissible when lo <= S_i <= hi.

A selection is a set I of window indices such that every i in I is admissible and no two selected windows overlap. Windows i and j (i < j) do not overlap exactly when j >= i + k.

Return a list of booleans of length m = max(0, n - k + 1). Entry i is True exactly when window i can be included in at least one valid selection; otherwise False.

Limits: 0 <= n <= 2000, 1 <= k <= n when n > 0, -10^9 <= a[i] <= 10^9, lo <= hi, -10^18 <= lo, hi <= 10^18. The solution must handle the largest sizes in about one second.

Worked example:
running_balance_window_constraints([10, 0, 10, 0, 0], 2, 9, 11)
returns [True, False, True, False].
Here m = 4 and S_0 = 10, S_1 = 20, S_2 = 10, S_3 = 0; only windows 0 and 2 are admissible, and they do not overlap, so entries 0 and 2 are True and entries 1 and 3 are False.
'''

ENTRY = "running_balance_window_constraints"

def brute(a, k, lo, hi):
    n = len(a)
    if k < 1 or k > n:
        return []
    m = n - k + 1
    sums = []
    for i in range(m):
        s = 0
        for p in range(1, k + 1):
            s += a[i + p - 1] * p
        sums.append(s)
    admissible = [lo <= s <= hi for s in sums]
    result = []
    for i in range(m):
        found = False
        if admissible[i]:
            others = [j for j in range(m) if j != i]
            for size in range(0, len(others) + 1):
                for combo in itertools.combinations(others, size):
                    chosen = tuple(sorted((i,) + combo))
                    ok = True
                    for j in chosen:
                        if not admissible[j]:
                            ok = False
                            break
                    if ok:
                        for x, y in zip(chosen, chosen[1:]):
                            if y < x + k:
                                ok = False
                                break
                    if ok:
                        found = True
                        break
                if found:
                    break
        result.append(found)
    return result

def gen_small(rng):
    cases = [
        ([], 1, 0, 0),
        ([7], 1, 7, 7),
        ([7], 2, 0, 10),
        ([7], 1, 6, 6),
        ([10, 0, 10, 0, 0], 2, 9, 11),
        ([1, 1, 1, 1, 1], 2, 3, 3),
        ([0], 1, 0, 0),
        ([0], 1, -1, -1),
        ([5, 5, 5, 5], 2, 15, 15),
        ([5, 5, 5, 5], 2, 10, 10),
        ([-5, -5, -5, -5], 2, -15, -15),
        ([-5, -5, -5, -5], 2, -10, -10),
        ([1, 2, 3, 4, 5, 6], 3, 9, 9),
        ([1, 2, 3, 4, 5, 6], 3, 100, 100),
        ([2, 4, 6, 8, 10], 2, 12, 12),
    ]
    for _ in range(20):
        n = rng.randint(0, 7)
        k = 1 if n == 0 else rng.randint(1, n)
        a = [rng.randint(-3, 3) for _ in range(n)]
        lo = rng.randint(-10, 10)
        hi = lo + rng.randint(0, 10)
        cases.append((a, k, lo, hi))
    return cases

def gen_large(rng):
    cases = []
    for k in (1, 500, 1000):
        n = 2000
        a = [rng.randint(-1000, 1000) for _ in range(n)]
        cases.append((a, k, -10 ** 15, 10 ** 15))
    return cases
