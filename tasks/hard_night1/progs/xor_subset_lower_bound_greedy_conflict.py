SPEC = '''
xor_subset_lower_bound_greedy_conflict

Function signature:
    xor_subset_lower_bound_greedy_conflict(values, target_mask, threshold, item_weights, conflict_weights)

You are given n integers in values, an 8-bit target_mask, an integer threshold, n item_weights, and n-1 conflict_weights.
Indices are 0-based. conflict_weights[i] applies only to the adjacent input pair (i, i + 1).

Choose a subset S of indices. Process the chosen indices in increasing order, maintaining r = 0. For each chosen index i in increasing order, set r = r xor values[i]. After every update, r must satisfy r > threshold. After the last update, r must also equal target_mask. The empty subset is valid only if r = 0 equals target_mask and r > threshold; with the allowed threshold range this makes the empty subset invalid.

The objective value of S is:
    sum(item_weights[i] for i in S)
    - sum(conflict_weights[i] for i in range(n - 1) if i in S and i + 1 in S)

Return a tuple (best_weight, chosen_indices), where best_weight is the maximum objective value over all valid subsets and chosen_indices is the corresponding list of 0-based indices. If no valid subset exists, return (None, []). If several subsets attain the maximum objective value, return the one whose index tuple is lexicographically smallest.

Input limits: 0 <= n <= 10000; 0 <= values[i] <= 255; 0 <= target_mask <= 255; 0 <= threshold <= 255; 0 <= item_weights[i] <= 1000; 0 <= conflict_weights[i] <= 1000. A solution must handle n = 10000 in about one second.

Worked example:
    values = [5, 3, 7]
    target_mask = 6
    threshold = 2
    item_weights = [10, 20, 30]
    conflict_weights = [4, 1]
    returns (26, [0, 1])
    Explanation: choosing indices 0 and 1 gives r = 5 after index 0 and r = 5 xor 3 = 6 after index 1. Both r values are > 2 and the final r equals 6. The objective is 10 + 20 - 4 = 26.
'''

ENTRY = "xor_subset_lower_bound_greedy_conflict"

def brute(values, target_mask, threshold, item_weights, conflict_weights):
    n = len(values)
    best_weight = None
    best_indices = None
    for size in range(n + 1):
        for idxs in combinations(range(n), size):
            r = 0
            ok = True
            for i in idxs:
                r ^= values[i]
                if r <= threshold:
                    ok = False
                    break
            if not ok:
                continue
            if r <= threshold:
                continue
            if r != target_mask:
                continue
            idx_set = set(idxs)
            obj = 0
            for i in idxs:
                obj += item_weights[i]
            for i in range(n - 1):
                if i in idx_set and i + 1 in idx_set:
                    obj -= conflict_weights[i]
            if best_weight is None or obj > best_weight:
                best_weight = obj
                best_indices = idxs
            elif obj == best_weight and idxs < best_indices:
                best_indices = idxs
    if best_indices is None:
        return (None, [])
    return (best_weight, list(best_indices))

def gen_small(rng):
    cases = [
        ([], 0, 0, [], []),
        ([5], 5, 0, [10], []),
        ([5], 5, 5, [10], []),
        ([5], 6, 0, [10], []),
        ([0], 0, 0, [10], []),
        ([255], 255, 254, [1000], []),
        ([255], 255, 255, [1000], []),
        ([1, 2], 3, 0, [1, 2], [0]),
        ([1, 2], 3, 1, [1, 2], [0]),
        ([5, 3, 7], 6, 2, [10, 20, 30], [4, 1]),
        ([4, 4], 0, 0, [5, 5], [0]),
        ([2, 3], 1, 0, [10, 10], [0]),
        ([2, 3], 1, 1, [10, 10], [0]),
        ([6, 3], 5, 0, [1, 100], [50]),
        ([6, 3], 5, 0, [1, 100], [200]),
        ([7, 7, 7], 7, 0, [5, 5, 5], [0, 0]),
        ([1, 2, 3], 0, 0, [9, 9, 9], [0, 0]),
        ([8, 9], 1, 0, [7, 8], [3]),
        ([0, 0], 0, 0, [1, 2], [0]),
        ([255, 255], 0, 0, [1, 2], [0]),
        ([255, 255], 255, 0, [1, 2], [0]),
    ]
    for _ in range(20):
        n = rng.randint(0, 5)
        values = [rng.randint(0, 15) for _ in range(n)]
        target = rng.randint(0, 15)
        threshold = rng.randint(0, 15)
        item = [rng.randint(0, 20) for _ in range(n)]
        conflict = [rng.randint(0, 20) for _ in range(n - 1)]
        cases.append((values, target, threshold, item, conflict))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 10000
        target = rng.randint(1, 255)
        threshold = rng.randint(0, target - 1)
        values = [rng.randint(0, 255) for _ in range(n)]
        values[0] = target
        item = [rng.randint(0, 1000) for _ in range(n)]
        conflict = [rng.randint(0, 1000) for _ in range(n - 1)]
        cases.append((values, target, threshold, item, conflict))
    return cases
