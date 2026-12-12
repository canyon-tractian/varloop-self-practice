import random

SPEC = '''
prefix_xor_threshold_count_with_rank(arr, threshold, top_k, snapshot_every)

arr: list of n ints, 0 <= arr[i] < 2**20, 0 <= n <= 200000.
threshold: int, 0 <= threshold < 2**20.
top_k: int, 1 <= top_k <= 20.
snapshot_every: positive int; it may be larger than n.

Compute prefix xor P_i = arr[0] ^ arr[1] ^ ... ^ arr[i-1] for i = 1..n. Do not include the empty prefix P_0.
A prefix index i (1..n) is hot when P_i >= threshold.
Snapshot indices are i = m * snapshot_every for m = 1, 2, ... while i <= n.
Let snap be the list of (i, P_i) for those snapshot indices.
Let snap_hot be the list of P_i values from snap whose P_i >= threshold.
Estimated hot count = len(snap_hot) * snapshot_every. Prefixes after the last snapshot index are not counted.
Ranked counts: group snap_hot by xor value. For each group, approximate count = group_size * snapshot_every. Return a list of [xor, approximate_count], sorted by approximate_count descending and ties broken by xor ascending, limited to top_k entries.
Snapshots: return a list of [i, P_i] for all snapshot indices, in increasing i order.
Return the tuple (estimated_hot_count, ranked, snapshots).

Input limits: n up to 200000, arr values and threshold below 2**20, top_k up to 20. A correct solution must handle the largest sizes in about a second.

Worked example:
prefix_xor_threshold_count_with_rank([1, 2, 3], 2, 2, 2)
P_1 = 1, P_2 = 3, P_3 = 0.
Snapshot indices: only i = 2, with P_2 = 3.
snap_hot = [3], so estimated_hot_count = 1 * 2 = 2.
ranked = [[3, 2]], snapshots = [[2, 3]].
Return (2, [[3, 2]], [[2, 3]]).
'''

ENTRY = "prefix_xor_threshold_count_with_rank"


def brute(arr, threshold, top_k, snapshot_every):
    n = len(arr)

    def prefix_xor_from(i):
        cur = 0
        for x in arr[:i]:
            cur ^= x
        return cur

    snap = []
    i = snapshot_every
    while i <= n:
        snap.append((i, prefix_xor_from(i)))
        i += snapshot_every

    snap_hot = [p for _, p in snap if p >= threshold]
    estimated = len(snap_hot) * snapshot_every

    counts = {}
    for p in snap_hot:
        counts[p] = counts.get(p, 0) + 1

    ranked = [(p, c * snapshot_every) for p, c in counts.items()]
    ranked.sort(key=lambda item: (-item[1], item[0]))
    ranked = [[p, c] for p, c in ranked[:top_k]]
    snapshots = [[i, p] for i, p in snap]
    return estimated, ranked, snapshots


def gen_small(rng):
    cases = [
        ([], 0, 1, 1),
        ([], 7, 2, 3),
        ([0], 0, 1, 1),
        ([0], 1, 1, 1),
        ([9], 9, 1, 1),
        ([9], 10, 1, 1),
        ([1, 2, 3], 2, 2, 2),
        ([5, 7], 3, 1, 1),
        ([1, 1, 1, 1], 0, 2, 1),
        ([3, 3, 3], 1, 2, 1),
        ([15, 15, 15, 15], 8, 2, 2),
        ([1, 2, 4, 8], 4, 2, 2),
        ([2, 2, 3], 3, 2, 1),
        ([7, 8, 9, 10], 5, 3, 2),
        ([0, 0, 0, 0, 0], 0, 2, 2),
        ([5, 5, 5, 5, 5, 5], 4, 2, 3),
    ]
    for _ in range(12):
        n = rng.randint(0, 8)
        arr = [rng.randint(0, 15) for _ in range(n)]
        threshold = rng.randint(0, 15)
        top_k = rng.randint(1, 3)
        snapshot_every = rng.randint(1, 4)
        cases.append((arr, threshold, top_k, snapshot_every))
    return cases


def gen_large(rng):
    n = 200000
    arr1 = [rng.randint(0, 2**20 - 1) for _ in range(n)]
    arr2 = [rng.randint(0, 2**20 - 1) for _ in range(n)]
    arr3 = [rng.randint(0, 2**20 - 1) for _ in range(n)]
    return [
        (arr1, 2**19, 20, 1),
        (arr2, 0, 20, 1),
        (arr3, 2**20 - 1, 20, 1),
    ]
