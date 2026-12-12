import random
import math
import itertools
import collections
import string
import re
import fractions
import functools
import heapq
import bisect

SPEC = '''
Task: delay_weighted_merge_rank_delay

Signature:
    delay_weighted_merge_rank_delay(streams, delays, budget, k)

Inputs:
    streams: list of k_streams lists of ints. Each list is sorted ascending.
             All keys across all lists are distinct. k_streams may be 0.
    delays: dict mapping each key to a nonnegative int delay weight.
    budget: nonnegative int latency budget.
    k: positive int, the requested emission rank.

Definitions:
    priority(key) = key + delays[key]
    Emission order: all keys sorted by (priority(key), key).
    Emit keys in emission order while the sum of their delays stays <= budget.
    If a key's delay would make the cumulative delay exceed budget, stop.
    Let x be the kth key emitted, counting from 1.
    Let rank(x) be the 1-based position of x in the ascending order of all keys.

Return:
    rank(x) if at least k keys can be emitted under the budget, otherwise -1.

Limits:
    Total number of keys n is at most 150000.
    k_streams is at most 8.
    delays are nonnegative ints up to 1000.
    budget is a nonnegative int up to 10^12.
    k is a positive int up to n.
    A solution must handle the largest inputs in about one second.

Worked example:
    streams = [[1, 100], [2, 200]]
    delays = {1: 100, 2: 0, 100: 0, 200: 0}
    budget = 1000
    k = 2

    priorities: 1 -> 101, 2 -> 2, 100 -> 100, 200 -> 200.
    emission order: 2, 100, 1, 200.
    all keys fit within budget, so the 2nd emitted key is 100.
    ascending order of all keys is [1, 2, 100, 200], so rank(100) = 3.
    return 3.
'''

ENTRY = "delay_weighted_merge_rank_delay"


def brute(streams, delays, budget, k):
    keys = [x for s in streams for x in s]
    if k <= 0 or not keys:
        return -1

    natural = keys.copy()
    natural.sort()

    emission = keys.copy()
    emission.sort(key=lambda x: (x + delays[x], x))

    total = 0
    emitted = []
    for x in emission:
        d = delays[x]
        if total + d > budget:
            break
        total += d
        emitted.append(x)
        if len(emitted) == k:
            x = emitted[-1]
            rank = 0
            for y in natural:
                rank += 1
                if y == x:
                    return rank
            return -1
    return -1


def gen_small(rng):
    cases = [
        ([], {}, 0, 1),
        ([[]], {}, 10, 1),
        ([[5]], {5: 0}, 0, 1),
        ([[5]], {5: 3}, 2, 1),
        ([[5]], {5: 3}, 3, 1),
        ([[1, 2]], {1: 0, 2: 0}, 0, 2),
        ([[1, 2]], {1: 5, 2: 0}, 5, 2),
        ([[1, 2]], {1: 5, 2: 0}, 4, 2),
        ([[1, 2]], {1: 10, 2: 9}, 100, 2),
        ([[1, 2]], {1: 20, 2: 19}, 100, 2),
        ([[10, 20, 30]], {10: 1, 20: 2, 30: 3}, 3, 2),
        ([[10, 20, 30]], {10: 1, 20: 2, 30: 3}, 2, 2),
        ([[1, 2, 3]], {1: 0, 2: 0, 3: 0}, 0, 3),
        ([[1, 2]], {1: 0, 2: 1}, 0, 2),
        ([[1, 3], [2, 4]], {1: 0, 2: 0, 3: 0, 4: 0}, 0, 4),
        ([[1, 100], [2, 200]], {1: 100, 2: 0, 100: 0, 200: 0}, 1000, 2),
        ([[1, 2], [3, 4]], {1: 5, 2: 4, 3: 4, 4: 5}, 100, 3),
        ([[7]], {7: 9}, 9, 1),
        ([[7]], {7: 9}, 8, 1),
        ([[10, 20]], {10: 0, 20: 0}, 0, 2),
        ([[-5, 5]], {-5: 0, 5: 0}, 0, 2),
        ([[1, 2]], {1: 0, 2: 1}, 0, 2),
        ([[9]], {9: 0}, 0, 1),
        ([[3, 1]], {3: 0, 1: 0}, 0, 2),  # invalid input? keep only valid below
    ]
    # Remove invalid unsorted case; keep only valid tuples.
    cases = [c for c in cases if all(s == sorted(s) for s in c[0])]

    for _ in range(12):
        m = rng.randint(1, 3)
        used = set()
        streams = []
        for _ in range(m):
            length = rng.randint(0, 4)
            keys = []
            while len(keys) < length:
                x = rng.randint(-10, 30)
                if x not in used:
                    used.add(x)
                    keys.append(x)
            keys.sort()
            streams.append(keys)
        delays = {x: rng.randint(0, 5) for s in streams for x in s}
        budget = rng.randint(0, 15)
        k = rng.randint(1, 6)
        cases.append((streams, delays, budget, k))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        m = 5
        length = 30000
        streams = []
        delays = {}
        for i in range(m):
            base = i * length
            s = list(range(base, base + length))
            streams.append(s)
            for x in s:
                delays[x] = rng.randint(0, 20)
        ordered = sorted(((x + delays[x], x) for x in delays), key=lambda item: item)
        k_req = 100000
        budget = sum(delays[x] for _, x in ordered[:k_req])
        cases.append((streams, delays, budget, k_req))
    return cases
