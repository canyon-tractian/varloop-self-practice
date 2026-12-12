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
windowed_decay_mode_rank_query(events, queries, window, decay)

events is a list of [t, key, w], given in nondecreasing t order.
queries is a list of [T, k], given in nondecreasing T order.
window is a float W >= 0. decay is a float r in (0, 1].
For an item at time t with weight w, its contribution at query time T is:
    w * r ** (T - t)
if 0 <= T - t <= W, otherwise 0.
For each query, compute the total weight of every key at time T.
Return a list with one answer per query.
The answer for k is the key with the kth largest total weight at T.
Ties in total weight are broken by choosing the lexicographically smaller key.
If fewer than k keys have positive total weight at T, return None for that query.
k is at least 1.
Return only plain Python literals: list, str, None.

Limits:
- 0 <= len(events) <= 20000
- 0 <= len(queries) <= 20000
- keys are strings of length 1..16 over lowercase letters
- 1 <= w <= 100
- times are integers in [0, 10**9]
- 0 <= window <= 1000
- 0 < decay <= 1
- 1 <= k <= 1000
- events and queries are nondecreasing in time
A solution must handle the largest sizes in about a second.

Worked example:
events = [[0, 'a', 10], [1, 'b', 10], [2, 'a', 5]]
queries = [[3, 1], [3, 2], [3, 3]]
window = 2.0
decay = 0.5
At T=3:
- 'a': item at t=2 contributes 5 * 0.5 ** 1 = 2.5
- 'b': item at t=1 contributes 10 * 0.5 ** 2 = 2.5
- 'a' from t=0 is outside the window
So weights are a=2.5, b=2.5.
Return ['a', 'b', None].
'''

ENTRY = "windowed_decay_mode_rank_query"


def brute(events, queries, window, decay):
    answers = []
    for T, k in queries:
        totals = {}
        for t, key, w in events:
            age = T - t
            if 0 <= age <= window:
                totals[key] = totals.get(key, 0.0) + w * (decay ** age)
        ranked = sorted(totals.items(), key=lambda item: (-item[1], item[0]))
        if k <= len(ranked):
            answers.append(ranked[k - 1][0])
        else:
            answers.append(None)
    return answers


def gen_small(rng):
    cases = [
        ([], [], 5.0, 0.5),
        ([], [[0, 1]], 5.0, 0.5),
        ([[0, 'a', 1]], [[0, 1]], 0.0, 1.0),
        ([[0, 'a', 1]], [[0, 2]], 10.0, 0.5),
        ([[0, 'a', 5], [1, 'a', 5]], [[1, 1]], 10.0, 1.0),
        ([[0, 'a', 5], [1, 'b', 5]], [[1, 1], [1, 2], [1, 3]], 10.0, 1.0),
        ([[0, 'b', 9], [1, 'a', 9]], [[1, 1], [1, 2]], 10.0, 1.0),
        ([[0, 'a', 1], [2, 'a', 1]], [[2, 1]], 1.0, 0.5),
        ([[0, 'a', 1], [2, 'a', 1]], [[2, 1]], 2.0, 0.5),
        ([[0, 'a', 100]], [[0, 1]], 0.0, 0.1),
        ([[0, 'a', 1], [1, 'b', 2], [2, 'c', 3]], [[2, 1], [2, 2], [2, 3], [2, 4]], 10.0, 1.0),
        ([[0, 'a', 1], [1, 'b', 1], [2, 'c', 1], [3, 'd', 1]], [[3, 2]], 10.0, 1.0),
        ([[0, 'a', 1], [1, 'a', 1], [2, 'a', 1]], [[2, 1]], 10.0, 0.9),
        ([[0, 'a', 1], [1, 'b', 1]], [[1, 1]], 0.5, 0.5),
        ([[0, 'a', 1], [1, 'b', 1]], [[1, 1]], 1.0, 0.5),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        q = rng.randint(0, 5)
        events = []
        t = 0
        for _ in range(n):
            t += rng.randint(0, 2)
            events.append([t, rng.choice(['a', 'b', 'c']), rng.randint(1, 10)])
        queries = []
        T = 0
        for _ in range(q):
            T += rng.randint(0, 2)
            queries.append([T, rng.randint(1, 4)])
        cases.append((events, queries, rng.choice([0.0, 1.0, 2.5, 10.0]), rng.choice([0.5, 0.9, 1.0])))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        q = 20000
        keys = ['k%04d' % i for i in range(5000)]
        events = []
        t = 0
        for i in range(n):
            t += rng.randint(0, 1)
            events.append([t, rng.choice(keys), rng.randint(1, 100)])
        queries = []
        T = 0
        for i in range(q):
            T += rng.randint(0, 1)
            queries.append([T, rng.randint(1, 20)])
        cases.append((events, queries, 20.0, 0.8))
    return cases
