import random

SPEC = '''
online_budget_xor_count(n, k, budget, inserts)

Task:
- Masks are n-bit integers y in [0, 2^n).
- Each inserted x is an n-bit integer. Its class is x % k.
- budget is a list of length k; class c may accept at most budget[c] inserts.
- Process inserts in order. If an insert's class has already accepted budget[class] inserts, the insert is rejected; otherwise it is accepted.
- After processing each insert, count masks y that are feasible: for every accepted insert x, the parity of the number of set bits in (y & x) is 0.
- Return a list of length len(inserts), where entry i is the number of feasible masks after insert i has been processed. A rejected insert repeats the previous feasible count.

Input limits:
- 0 <= n <= 22
- 1 <= k <= 8
- budget has length k, 0 <= budget[c] <= 4000
- 0 <= len(inserts) <= 4000
- 0 <= x < 2^n for every inserted x
- The solution must handle the largest sizes in about one second.

Worked example:
online_budget_xor_count(3, 2, [1, 1], [1, 2, 3]) == [4, 2, 2]
'''

ENTRY = "online_budget_xor_count"


def brute(n, k, budget, inserts):
    class_counts = [0] * k
    accepted = []
    out = []

    def count_feasible():
        total = 0
        for y in range(1 << n):
            ok = True
            for x in accepted:
                if bin(y & x).count("1") % 2 != 0:
                    ok = False
                    break
            if ok:
                total += 1
        return total

    for x in inserts:
        c = x % k
        if class_counts[c] >= budget[c]:
            out.append(count_feasible())
            continue
        class_counts[c] += 1
        accepted.append(x)
        out.append(count_feasible())
    return out


def gen_small(rng):
    cases = [
        (0, 1, [5], []),
        (1, 1, [1], []),
        (1, 1, [1], [0]),
        (1, 1, [1], [1]),
        (1, 1, [0], [1]),
        (2, 2, [1, 1], [1, 2, 3]),
        (2, 2, [0, 0], [0, 1, 2, 3]),
        (3, 2, [1, 1], [1, 2, 3]),
        (3, 2, [2, 0], [1, 3, 5]),
        (4, 3, [1, 2, 1], [0, 5, 6, 15]),
        (4, 1, [2], [0, 0, 1, 2]),
        (5, 2, [1, 1], [31, 30, 16, 1]),
    ]
    for _ in range(18):
        n = rng.randint(0, 4)
        k = rng.randint(1, 3)
        budget = [rng.randint(0, 2) for _ in range(k)]
        m = rng.randint(0, 6)
        inserts = [rng.randint(0, (1 << n) - 1) for _ in range(m)]
        cases.append((n, k, budget, inserts))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 22
        k = 4
        budget = [2000, 2000, 2000, 2000]
        inserts = [rng.getrandbits(n) for _ in range(3000)]
        cases.append((n, k, budget, inserts))
    return cases
