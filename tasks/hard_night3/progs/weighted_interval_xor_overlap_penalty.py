SPEC = '''
weighted_interval_xor_overlap_penalty(intervals, xor_conflict, penalty)

Input:
- intervals: a list of triples (left, right, weight). left and right are nonnegative integers with left <= right; they do not affect the xor conflict. weight is an integer in [0, 15].
- xor_conflict: an integer in [0, 15].
- penalty: an integer in [-10, 10].

A subset S of interval indices is xor-conflict-free if, for every pair i < j in S,
weight[i] xor weight[j] != xor_conflict.

The score of S is:
sum(weight[i] for i in S) - penalty * len(S).

Return a tuple (best_score, chosen_indices), where chosen_indices is a list of indices into intervals in increasing order.
Choose S to maximize score. Tie-breaking:
1. larger score wins;
2. otherwise, larger len(S) wins;
3. otherwise, lexicographically smaller chosen_indices wins.

The empty subset is always valid.

Input size limits:
- len(intervals) up to 4000;
- weight and xor_conflict in [0, 15];
- penalty in [-10, 10];
- left, right in [0, 1000].
The solution must handle the largest sizes in about a second.

Worked example:
intervals = [(0, 0, 1), (0, 0, 0), (0, 0, 2)]
xor_conflict = 1
penalty = 0
Return (3, [0, 2]).
'''

ENTRY = "weighted_interval_xor_overlap_penalty"

def brute(intervals, xor_conflict, penalty):
    best_score = 0
    best_count = 0
    best_indices = ()

    n = len(intervals)
    for size in range(0, n + 1):
        for indices in itertools.combinations(range(n), size):
            ok = True
            score = 0
            for a in range(len(indices)):
                wa = intervals[indices[a]][2]
                for b in range(a + 1, len(indices)):
                    wb = intervals[indices[b]][2]
                    if (wa ^ wb) == xor_conflict:
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                continue
            score = sum(intervals[i][2] for i in indices) - penalty * len(indices)
            if (score > best_score or
                (score == best_score and len(indices) > best_count) or
                (score == best_score and len(indices) == best_count and indices < best_indices)):
                best_score = score
                best_count = len(indices)
                best_indices = indices

    return (best_score, list(best_indices))

def gen_small(rng):
    cases = [
        ([], 0, 0),
        ([(0, 0, 5)], 1, 0),
        ([(0, 0, 7)], 0, 2),
        ([(0, 0, 1), (0, 0, 0)], 1, 0),
        ([(0, 0, 1), (0, 0, 2)], 1, 0),
        ([(0, 0, 1), (0, 0, 2), (0, 0, 3)], 15, 0),
        ([(0, 0, 5), (0, 0, 5), (0, 0, 6)], 0, 0),
        ([(0, 0, 5), (0, 0, 6)], 0, 0),
        ([(0, 0, 10), (0, 0, 10)], 1, 3),
        ([(0, 0, 0), (0, 0, 0)], 1, -2),
        ([(0, 0, 3), (0, 0, 3)], 1, 0),
        ([(0, 0, 15), (0, 0, 0)], 15, 0),
        ([(0, 0, 15), (0, 0, 15)], 15, 0),
        ([(0, 0, 0)], 0, 0),
        ([], 15, 5),
    ]
    for _ in range(20):
        m = rng.randint(0, 5)
        intervals = []
        for _ in range(m):
            left = rng.randint(0, 3)
            right = left + rng.randint(0, 2)
            intervals.append((left, right, rng.randint(0, 3)))
        cases.append((intervals, rng.randint(0, 3), rng.randint(-1, 2)))
    return cases

def gen_large(rng):
    cases = []
    for i in range(3):
        m = 4000
        intervals = []
        for _ in range(m):
            left = rng.randint(0, 1000)
            right = left + rng.randint(0, 20)
            intervals.append((left, right, rng.randint(0, 15)))
        if i == 0:
            xor_conflict = 0
        else:
            xor_conflict = rng.randint(1, 15)
        penalty = rng.randint(0, 2)
        cases.append((intervals, xor_conflict, penalty))
    return cases
