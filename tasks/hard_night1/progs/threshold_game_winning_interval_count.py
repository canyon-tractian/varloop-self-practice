import random

SPEC = '''
threshold_game_winning_interval_count(intervals, thresholds)

You are given a finite adversarial game on intervals.

Input:
- intervals: a list of n intervals [l, r], where 0 <= l <= r <= 10^9.
- thresholds: a list of m distinct integers, each between 0 and 10^9 inclusive.

Game rules:
- The state is a multiset of remaining intervals together with a current threshold t.
- A move consists of choosing one remaining interval [l, r] such that l <= t <= r.
- That interval is removed from the multiset, and the current threshold becomes r.
- If no remaining interval contains the current threshold t, the player to move loses.
- Otherwise, the player to move wins if there exists a move to a state from which the opponent loses.
- A threshold t is winning if the player to move wins from the initial state (intervals, t).

Return the number of distinct thresholds in thresholds that are winning.

Limits:
- 0 <= n <= 2000.
- 0 <= m <= 2000.
- 0 <= l <= r <= 10^9.
- thresholds contains distinct integers.
- The solution must handle the largest sizes in about a second.

Worked example:
threshold_game_winning_interval_count([[1, 2], [2, 3]], [1, 2, 3]) returns 2, because thresholds 2 and 3 are winning and threshold 1 is not.
'''

ENTRY = "threshold_game_winning_interval_count"


def brute(intervals, thresholds):
    ivs = tuple(sorted((int(l), int(r)) for l, r in intervals))
    memo = {}

    def win(state, t):
        key = (state, t)
        if key in memo:
            return memo[key]
        for i in range(len(state)):
            l, r = state[i]
            if l <= t <= r:
                nxt = state[:i] + state[i + 1:]
                if not win(nxt, r):
                    memo[key] = True
                    return True
        memo[key] = False
        return False

    count = 0
    for t in thresholds:
        if win(ivs, int(t)):
            count += 1
    return count


def gen_small(rng):
    cases = [
        ([], []),
        ([], [0]),
        ([], [10 ** 9]),
        ([[0, 0]], [0]),
        ([[0, 0]], [1]),
        ([[10 ** 9, 10 ** 9]], [10 ** 9]),
        ([[10 ** 9, 10 ** 9]], [10 ** 9 - 1]),
        ([[1, 2], [2, 3]], [1, 2, 3]),
        ([[1, 2], [2, 3]], [1]),
        ([[1, 2], [2, 3]], [2]),
        ([[1, 2], [2, 3]], [3]),
        ([[1, 2], [2, 3]], [1, 3, 2]),
        ([[1, 2], [1, 2]], [1, 2]),
        ([[1, 2], [1, 2]], [1]),
        ([[2, 2], [1, 3]], [2]),
        ([[1, 3], [2, 4]], [2, 3, 4]),
        ([[1, 4], [2, 3]], [2, 3]),
        ([[1, 2], [3, 4]], [2, 3]),
        ([[1, 3], [2, 5], [4, 6]], [2, 4, 5]),
        ([[1, 5], [2, 3], [4, 6]], [3, 4]),
        ([[1, 2], [2, 2], [3, 4]], [2]),
        ([[1, 2], [2, 3], [3, 4]], [1, 2, 3, 4]),
        ([[1, 2], [2, 3], [3, 4]], [1, 4]),
        ([[5, 5], [5, 5]], [5]),
        ([[1, 2], [2, 3], [3, 4], [4, 5]], [1, 2, 3, 4, 5]),
        ([[1, 2], [2, 3], [3, 4], [4, 5]], [2, 4]),
        ([[1, 2], [2, 3], [3, 4], [4, 5]], [1, 2, 3, 4, 5, 6]),
    ]
    for _ in range(8):
        n = rng.randint(0, 4)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 4)
            r = l + rng.randint(0, 3)
            intervals.append([l, r])
        m = rng.randint(0, 6)
        thresholds = list(range(0, 6))
        rng.shuffle(thresholds)
        thresholds = thresholds[:m]
        cases.append((intervals, thresholds))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 10 ** 9 - 10 ** 6)
            r = l + rng.randint(0, 10 ** 6)
            intervals.append([l, r])
        m = 2000
        thresholds = sorted(rng.sample(list(range(0, 100000)), m))
        cases.append((intervals, thresholds))
    return cases
