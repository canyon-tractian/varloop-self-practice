import random

SPEC = '''
tournament_seed_assignment_max_score(n, w, pairs, forbidden)

You are assigning seed labels to bracket slots.

- Slots are indexed 0, 1, ..., n-1.
- w is a list of n integers: w[i] is the favorite score of slot i.
- pairs is a list of ordered pairs (i, j). Each pair means slot i must receive a seed label no larger than slot j.
- forbidden is a list of pairs that are ignored.
- A valid assignment is a list labels of length n containing each integer from 1 to n exactly once.
- For every pair (i, j) in pairs that is not in forbidden, require labels[i] <= labels[j].
- The score of an assignment is sum(w[i] * (n + 1 - labels[i]) for i in range(n)).
- Return the maximum possible score and an optimal labels list as a tuple (score, labels).
- If several optimal labels lists exist, return the lexicographically smallest one.
- If no valid assignment exists, return (None, None).
- For n = 0, return (0, []).

Input limits: 0 <= n <= 3000, len(w) = n, 0 <= len(pairs) <= 6000, forbidden is a subset of pairs, and w values are integers from 0 to 10000. The solution must handle the largest sizes in about one second.

Worked example:
tournament_seed_assignment_max_score(3, [3, 2, 1], [(0, 1), (1, 2)], [])
returns (14, [1, 2, 3]).
'''

ENTRY = "tournament_seed_assignment_max_score"

def brute(n, w, pairs, forbidden):
    from itertools import permutations
    if n == 0:
        return (0, [])
    forbidden_set = set(forbidden)
    constraints = [(i, j) for i, j in pairs if (i, j) not in forbidden_set]
    best_score = None
    best_labels = None
    for perm in permutations(range(1, n + 1)):
        ok = True
        for i, j in constraints:
            if perm[i] > perm[j]:
                ok = False
                break
        if not ok:
            continue
        score = sum(w[i] * (n + 1 - perm[i]) for i in range(n))
        if best_score is None or score > best_score:
            best_score = score
            best_labels = list(perm)
    if best_labels is None:
        return (None, None)
    return (best_score, best_labels)

def gen_small(rng):
    tuples = [
        (0, [], [], []),
        (1, [5], [], []),
        (2, [10, 20], [(0, 1)], []),
        (2, [10, 20], [(0, 1)], [(0, 1)]),
        (2, [10, 20], [(0, 1), (1, 0)], []),
        (3, [1, 2, 3], [(0, 1), (1, 2)], []),
        (3, [3, 2, 1], [(0, 1), (1, 2)], []),
        (3, [5, 5, 5], [(0, 1), (1, 2)], []),
        (4, [1, 2, 3, 4], [(0, 2), (1, 3)], []),
        (4, [4, 3, 2, 1], [(0, 2), (1, 3)], []),
        (4, [1, 2, 3, 4], [(0, 1), (0, 2), (1, 2)], []),
        (4, [1, 2, 3, 4], [(0, 1), (0, 2), (1, 2)], [(0, 2)]),
        (5, [5, 4, 3, 2, 1], [(0, 1), (1, 2), (2, 3), (3, 4)], []),
        (5, [1, 2, 3, 4, 5], [(0, 1), (1, 2), (2, 3), (3, 4)], []),
        (5, [2, 2, 2, 2, 2], [(0, 1), (1, 2), (2, 3), (3, 4)], []),
        (5, [10, 1, 9, 1, 8], [(0, 2), (1, 3), (2, 4)], []),
        (6, [1, 2, 3, 4, 5, 6], [(0, 3), (1, 4), (2, 5)], []),
        (6, [6, 5, 4, 3, 2, 1], [(0, 3), (1, 4), (2, 5)], []),
        (6, [1, 1, 1, 1, 1, 1], [(0, 1), (2, 3), (4, 5)], []),
        (6, [3, 1, 2, 4, 5, 6], [(0, 2), (1, 3), (2, 4), (3, 5)], []),
        (7, [7, 6, 5, 4, 3, 2, 1], [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6)], []),
        (7, [1, 2, 3, 4, 5, 6, 7], [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6)], []),
        (7, [2, 2, 2, 2, 2, 2, 2], [(0, 1), (2, 3), (4, 5)], []),
        (8, [8, 7, 6, 5, 4, 3, 2, 1], [(0, 4), (1, 5), (2, 6), (3, 7)], []),
        (8, [1, 2, 3, 4, 5, 6, 7, 8], [(0, 4), (1, 5), (2, 6), (3, 7)], []),
    ]
    for _ in range(10):
        n = rng.randint(0, 4)
        w = [rng.randint(0, 10) for _ in range(n)]
        pairs = []
        for i in range(n):
            for j in range(n):
                if i != j and rng.random() < 0.15:
                    pairs.append((i, j))
        forbidden = [p for p in pairs if rng.random() < 0.3]
        tuples.append((n, w, pairs, forbidden))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 3000
        w = [rng.randint(0, 10000) for _ in range(n)]
        order = list(range(n))
        rng.shuffle(order)
        pos = {v: i for i, v in enumerate(order)}
        pair_set = set()
        while len(pair_set) < 6000:
            i = rng.randrange(n)
            j = rng.randrange(n)
            if i == j:
                continue
            a, b = (i, j) if pos[i] < pos[j] else (j, i)
            pair_set.add((a, b))
        pairs = list(pair_set)
        forbidden = [p for p in pairs if rng.random() < 0.1]
        tuples.append((n, w, pairs, forbidden))
    return tuples
