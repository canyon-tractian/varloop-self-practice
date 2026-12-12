```python
import itertools
import math

SPEC = '''
fractional_knapsack_submodular_item_rounding(weights, marginal_rewards, capacity)

You are given n item types. `weights` is a list of n integers; every weight is 1. `marginal_rewards` is a list of n lists of positive floats. For item i, `marginal_rewards[i][j]` (0-based j) is the marginal reward of the (j+1)-th copy of item i. Each list is nonincreasing: marginal_rewards[i][j] >= marginal_rewards[i][j+1]. A copy cannot be split; item i may be taken at most len(marginal_rewards[i]) times.

Choose integer counts x_i (0 <= x_i <= len(marginal_rewards[i])) so that sum_i x_i * weights[i] <= capacity. The value of taking x_i copies of item i is sum_{j=0}^{x_i-1} ceil(marginal_rewards[i][j]), where ceil rounds each ordinal's marginal reward up to the next integer. The total value is the sum over items. Return the maximum possible total value as an integer.

Input limits: 0 <= n <= 1000; 0 <= capacity <= 1000; each marginal list has length at most 20; all marginal rewards are positive floats and lists are nonincreasing. The largest instances must be solved in about one second.

Worked example: weights=[1,1], marginal_rewards=[[5.5,4.5],[5.5,4.5]], capacity=2. The rounded ordinal values are [6,5] for each item. Taking one copy of each item gives 6+6=12 and uses weight 2; taking two copies of one item gives 6+5=11. The maximum value is 12.
'''

ENTRY = "fractional_knapsack_submodular_item_rounding"

def brute(weights, marginal_rewards, capacity):
    max_counts = [len(mr) for mr in marginal_rewards]
    best = 0
    for counts in itertools.product(*[range(mc + 1) for mc in max_counts]):
        if sum(c * w for c, w in zip(counts, weights)) <= capacity:
            total = 0
            for i, c in enumerate(counts):
                for j in range(c):
                    total += math.ceil(marginal_rewards[i][j])
            if total > best:
                best = total
    return best

def gen_small(rng):
    cases = [
        ([], [], 0),
        ([1], [[]], 0),
        ([1], [[5.5]], 0),
        ([1], [[5.5]], 1),
        ([1], [[5.5, 4.5]], 1),
        ([1], [[5.5, 4.5]], 2),
        ([1], [[5.5, 4.5]], 3),
        ([1, 1], [[5.5], [5.5]], 1),
        ([1, 1], [[5.5], [5.5]], 2),
        ([1, 1], [[5.5, 4.5], [5.5, 4.5]], 2),
        ([1, 1], [[5.5, 4.5], [5.5, 4.5]], 4),
        ([1, 1], [[5.5, 4.5], [5.5, 4.5]], 5),
        ([1, 1, 1], [[3.5], [3.5], [3.5]], 2),
        ([1, 1, 1], [[3.5], [3.5], [3.5]], 3),
        ([1, 1], [[10.5, 9.5, 8.5], [10.5, 9.5, 8.5]], 3),
        ([1, 1], [[10.5, 9.5, 8.5], [10.5, 9.5, 8.5]], 6),
        ([1, 1], [[10.5, 9.5, 8.5], [10.5, 9.5, 8.5]], 7),
        ([1, 1], [[0.5], [0.5]], 2),
        ([1, 1], [[0.5], [0.5]], 3),
        ([1, 1], [[100.5], [99.5]], 1),
        ([1, 1], [[100.5], [99.5]], 2),
        ([1, 1], [[100.5, 1.5], [99.5, 1.5]], 2),
        ([1, 1], [[100.5, 1.5], [99.5, 1.5]], 4),
        ([1, 1], [[100.5, 1.5], [99.5, 1.5]], 5),
        ([1, 1], [[2.5, 2.5], [2.5, 2.5]], 2),
        ([1, 1], [[2.5, 2.5], [2.5, 2.5]], 4),
    ]
    for _ in range(10):
        n = rng.randint(0, 3)
        weights = [1] * n
        mr = []
        for _ in range(n):
            k = rng.randint(0, 3)
            base = rng.randint(1, 5) + 0.5
            mr.append([base - 0.5 * j for j in range(k)])
        cap = rng.randint(0, 4)
        cases.append((weights, mr, cap))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1000
        weights = [1] * n
        mr = []
        for _ in range(n):
            k = 20
            base = rng.randint(10, 100) + 0.5
            mr.append