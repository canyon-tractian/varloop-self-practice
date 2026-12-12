import random
import itertools

SPEC = '''
minimum_rank_update_under_sliding_xor_threshold(values, window, threshold, rank_cost)

Task:
  values is a list of n integers. window is an integer w with 1 <= w <= n. threshold is an integer T with 0 <= T < 2^16. rank_cost is a list of w nonnegative integers.

  For every sliding window values[i:i+w], in left-to-right order:
    1. Compute x = values[i] XOR values[i+1] XOR ... XOR values[i+w-1].
    2. If x <= threshold, apply the update to the window by adding 1 to every value in the window. Otherwise leave the window unchanged.
    3. Assign ranks 1..w to the w updated values, one rank per value. The cost of assigning rank r to value v is:
         rank_cost[r-1] + (v % (r + 1))
       Choose the assignment of ranks to values that minimizes the sum of these costs.
    4. Append that minimum sum to the output list.

Return:
  A list of n - w + 1 integers, one per window, in left-to-right order.

Limits:
  1 <= n <= 5000, 1 <= w <= 12, 0 <= values[i] < 2^16, 0 <= threshold < 2^16,
  0 <= rank_cost[j] <= 999. The solution must handle the largest sizes in about a second.

Worked example:
  minimum_rank_update_under_sliding_xor_threshold([1, 2, 3], 2, 5, [10, 20])
  returns [30, 30].
  Window [1, 2] has XOR 3 <= 5, so it becomes [2, 3]; the minimum rank-assignment cost is 30.
  Window [2, 3] has XOR 1 <= 5, so it becomes [3, 4]; the minimum rank-assignment cost is 30.
'''

ENTRY = "minimum_rank_update_under_sliding_xor_threshold"

def brute(values, window, threshold, rank_cost):
    n = len(values)
    w = window
    out = []
    for i in range(0, n - w + 1):
        win = list(values[i:i + w])
        x = 0
        for v in win:
            x ^= v
        if x <= threshold:
            win = [v + 1 for v in win]
        best = None
        for perm in itertools.permutations(range(1, w + 1)):
            total = 0
            for v, r in zip(win, perm):
                total += rank_cost[r - 1] + (v % (r + 1))
            if best is None or total < best:
                best = total
        out.append(best)
    return out

def gen_small(rng):
    cases = [
        ([0], 1, 0, [0]),
        ([65535], 1, 65535, [999]),
        ([1, 2], 2, 0, [5, 7]),
        ([1, 2], 2, 3, [5, 7]),
        ([3, 3, 3], 2, 0, [1, 2]),
        ([4, 4, 4, 4], 2, 1, [2, 2]),
        ([1, 2, 3], 2, 5, [10, 20]),
        ([5, 5, 5, 5, 5], 3, 0, [1, 2, 3]),
        ([7, 8, 9, 10, 11], 5, 100, [4, 3, 2, 1, 0]),
        ([2, 4, 6, 8], 2, 15, [9, 9]),
        ([1, 1, 2, 3, 5, 8], 3, 7, [6, 5, 4]),
        ([0, 0, 0, 1], 4, 0, [0, 0, 0, 0]),
        ([9, 9, 8, 8, 7, 7], 2, 2, [3, 4]),
        ([6, 1, 6, 1, 6], 2, 0, [8, 1]),
        ([10, 20, 30, 40, 50], 5, 0, [1, 1, 1, 1, 1]),
        ([2, 3, 5, 7, 11, 13], 6, 4096, [1, 2, 3, 4, 5, 6]),
        ([8, 8, 8, 8], 4, 0, [7, 7, 7, 7]),
        ([1, 2, 4, 8, 16, 32], 3, 31, [2, 4, 6]),
        ([13, 29, 17, 31], 2, 5, [11, 13]),
        ([0, 1, 0, 1, 0, 1], 2, 1, [3, 5]),
    ]
    for _ in range(25):
        n = rng.randint(1, 6)
        w = rng.randint(1, n)
        values = [rng.randint(0, 31) for _ in range(n)]
        threshold = rng.randint(0, 31)
        rank_cost = [rng.randint(0, 20) for _ in range(w)]
        cases.append((values, w, threshold, rank_cost))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 5000
        w = 12
        values = [rng.randint(0, 65535) for _ in range(n)]
        threshold = rng.randint(0, 65535)
        rank_cost = [rng.randint(0, 999) for _ in range(w)]
        cases.append((values, w, threshold, rank_cost))
    return cases
