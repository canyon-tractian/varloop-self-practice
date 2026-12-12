SPEC = '''dynamic_median_balance_after_insert(insertions) -> list[bool]

You are given a stream of weighted insertions. `insertions` is a list of `(value, weight)` tuples, where `value` is an integer and `weight` is a positive integer. Each insertion adds `weight` copies of `value` to the current multiset.

After every insertion, compute the weighted median of the current multiset and answer whether it equals the value inserted at that step.

Weighted median definition: let the distinct values be v1 < v2 < ... < vk with current weights c1, ..., ck, and let W = c1 + ... + ck. The weighted median is the smallest v_j such that c1 + ... + cj >= W / 2. For even W this is the lower weighted median.

Return a list of booleans of length len(insertions): the i-th boolean is True iff, after inserting insertions[i], the weighted median equals insertions[i][0].

Limits: 0 <= len(insertions) <= 200000; -10^9 <= value <= 10^9; 1 <= weight <= 10^9. The solution must handle the largest sizes in about one second.

Worked example:
insertions = [(2, 1), (4, 1), (2, 1)]
After step 1: total weight 1, median 2, inserted value 2 -> True.
After step 2: total weight 2, values {2:1, 4:1}, cumulative weight reaches 1 at value 2, so median 2, inserted value 4 -> False.
After step 3: total weight 3, values {2:2, 4:1}, cumulative weight reaches 2 at value 2, so median 2, inserted value 2 -> True.
Return [True, False, True].
'''

ENTRY = "dynamic_median_balance_after_insert"

def brute(insertions):
    counts = {}
    total = 0
    answers = []
    for value, weight in insertions:
        counts[value] = counts.get(value, 0) + weight
        total += weight
        values = sorted(counts)
        cum = 0
        median = None
        for v in values:
            cum += counts[v]
            if 2 * cum >= total:
                median = v
                break
        answers.append(median == value)
    return answers

def gen_small(rng):
    return [
        ([],),
        ((5, 3),),
        ((-7, 2),),
        ((5, 1), (5, 1)),
        ((1, 1), (2, 1)),
        ((1, 2), (2, 1)),
        ((1, 1), (2, 2)),
        ((1, 2), (2, 2)),
        ((2, 2), (1, 2)),
        ((1, 1), (2, 1), (3, 1)),
        ((2, 1), (1, 1), (3, 1)),
        ((10**9, 1), (-10**9, 1)),
        ((-10**9, 1), (10**9, 1)),
        ((0, 100), (1, 1)),
        ((0, 1), (1, 100)),
        ((5, 2), (5, 3), (7, 1)),
        ((5, 3), (5, 2), (7, 1)),
        ((5, 2), (7, 2), (5, 2)),
        ((1, 1), (1, 1), (2, 1), (2, 1)),
        ((1, 1), (2, 1), (1, 1), (2, 1)),
        ((3, 1), (3, 1), (3, 1)),
        ((9, 5), (1, 5), (9, 5)),
        ((1, 5), (9, 5), (1, 5)),
        ((2, 3), (2, 3), (4, 1), (4, 1)),
        ((4, 1), (2, 3), (4, 1), (2, 3)),
        ((10, 1), (20, 1), (30, 1), (40, 1)),
        ((40, 1), (30, 1), (20, 1), (10, 1)),
        ((1, 4), (2, 4), (3, 4)),
        ((3, 4), (2, 4), (1, 4)),
        ((5, 1), (5, 1), (5, 1), (5, 1), (6, 1)),
    ]

def gen_large(rng):
    n = 200000
    case_a = [(rng.randint(-10**6, 10**6), rng.randint(1, 100)) for _ in range(n)]
    case_b = [(i + 1, 1) for i in range(n)]
    case_c = [(rng.choice([-5, -1, 0, 1, 5]), rng.randint(1, 1000)) for _ in range(n)]
    return [(case_a,), (case_b,), (case_c,)]
