SPEC = '''
Weighted interval scheduling with pairing rewards.

Function signature:
weighted_interval_scheduling_with_pairing_rewards(intervals, rewards)

Input:
- intervals: list of n triples (start, end, weight). start and end are integers with start < end. weight is an integer. Intervals are half-open [start, end). Two intervals are compatible iff one ends at or before the other starts.
- rewards: list of triples (i, j, reward), where 0 <= i < j < n, and reward is an integer. No unordered pair appears more than once. A reward is collected only when both intervals i and j are selected.
- The selected set must be pairwise compatible (non-overlapping). The objective is the sum of selected weights plus the sum of rewards for selected pairs. Return the maximum possible objective as an integer. The empty set is always allowed and yields 0.

Rules:
- Intervals may touch (end == start) and are compatible.
- Pairing rewards are not limited to adjacent intervals; any compatible pair may have a reward.
- Weights and rewards may be negative.
- n may be 0.
- Input size limits: 0 <= n <= 2500; len(rewards) <= 5000. A solution must handle n = 2500 and len(rewards) = 5000 in about one second.

Worked example:
intervals = [(0, 10, 5), (1, 2, 100), (2, 3, 100), (5, 6, 50)]
rewards = [(1, 2, 30), (1, 3, 40), (2, 3, 60)]

The best selection is intervals 1 and 2: weights 100 + 100 and reward 30, for a total of 230.
'''

ENTRY = "weighted_interval_scheduling_with_pairing_rewards"

def brute(intervals, rewards):
    n = len(intervals)
    best = 0
    for mask in range(1, 1 << n):
        sel = [i for i in range(n) if (mask >> i) & 1]
        ok = True
        for a in range(len(sel)):
            i = sel[a]
            si, ei, _ = intervals[i]
            for b in range(a + 1, len(sel)):
                j = sel[b]
                sj, ej, _ = intervals[j]
                if max(si, sj) < min(ei, ej):
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            continue
        total = 0
        for i in sel:
            total += intervals[i][2]
        for i, j, reward in rewards:
            if ((mask >> i) & 1) and ((mask >> j) & 1):
                total += reward
        if total > best:
            best = total
    return best

def gen_small(rng):
    cases = []
    cases.append(([], []))
    cases.append(([(0, 1, 0)], []))
    cases.append(([(0, 10, 5), (1, 2, 100), (2, 3, 100), (5, 6, 50)],
                  [(1, 2, 30), (1, 3, 40), (2, 3, 60)]))
    cases.append(([(0, 5, 10), (5, 10, 10), (10, 15, 10)], []))
    cases.append(([(0, 10, 10 ** 9), (1, 2, -10 ** 9)], []))
    cases.append(([(0, 10, -100), (1, 2, -50)], []))
    cases.append(([(0, 10, 5), (2, 3, 7), (4, 5, 9)],
                  [(0, 1, 100), (0, 2, 100), (1, 2, 100)]))
    cases.append(([(0, 2, 1), (2, 4, 2), (4, 6, 3)],
                  [(0, 1, 10), (1, 2, 20), (0, 2, 30)]))
    cases.append(([(0, 10, 100), (0, 10, 100)], []))
    cases.append(([(0, 5, 1), (5, 10, 2), (10, 15, 3), (15, 20, 4)],
                  [(0, 3, 100)]))
    cases.append(([(0, 10, 1), (1, 2, 2), (3, 4, 3), (5, 6, 4), (7, 8, 5)],
                  [(1, 2, 10), (2, 3, 10), (3, 4, 10), (1, 3, 10), (2, 4, 10), (1, 4, 10)]))
    while len(cases) < 30:
        n = rng.randint(0, 7)
        intervals = []
        for _ in range(n):
            s = rng.randint(0, 20)
            e = s + rng.randint(1, 5)
            w = rng.randint(-20, 50)
            intervals.append((s, e, w))
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        rng.shuffle(pairs)
        rewards = []
        for i, j in pairs[:rng.randint(0, min(4, len(pairs)))]:
            rewards.append((i, j, rng.randint(-30, 80)))
        cases.append((intervals, rewards))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2500
        intervals = []
        for _ in range(n):
            s = rng.randint(0, 100000)
            e = s + rng.randint(1, 50)
            w = rng.randint(-1000, 1000)
            intervals.append((s, e, w))
        rewards = []
        seen = set()
        while len(rewards) < 4000:
            i = rng.randint(0, n - 1)
            j = rng.randint(0, n - 1)
            if i == j:
                continue
            if i > j:
                i, j = j, i
            if (i, j) in seen:
                continue
            seen.add((i, j))
            rewards.append((i, j, rng.randint(-500, 500)))
        cases.append((intervals, rewards))
    return cases
