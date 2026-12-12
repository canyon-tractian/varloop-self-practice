import random

SPEC = '''
count_substring_xor_paths_budgeted(s, alphabet, weights, transitions, start, terminals, budget, xor_target)

Return the number of nonempty substrings t of s such that both conditions hold:

1. The integer xor of the weights of the characters in t equals xor_target.
2. The minimal automaton traversal length of t is at most budget.

Definitions:
- alphabet is a list of distinct characters.
- weights is a list of integers, one per character in alphabet, each in [0, 15].
- transitions is a list of m lists, one per state, each of length len(alphabet); every entry is a state index in [0, m - 1].
- start is a state index.
- terminals is a list of distinct state indices that are terminal; it may be empty.
- For a state q, dist(q) is the least number of transitions from q to a state in terminals. dist(q) = 0 if q is terminal, and dist(q) = infinity if no path from q reaches a terminal state.
- For a substring t, let q(t) be the state reached from start by reading t. The minimal automaton traversal length of t is |t| + dist(q(t)). If q(t) cannot reach a terminal state, the condition is false.
- The integer xor of t is the xor of the weights of its characters.

Input size limits:
- 0 <= len(s) <= 5000.
- 2 <= len(alphabet) <= 4.
- 1 <= m <= 8.
- 0 <= start < m.
- terminals is a subset of [0, m - 1].
- 0 <= budget <= 5000.
- 0 <= xor_target <= 15.
- weights entries are in [0, 15].

The solution must handle the largest allowed sizes in about a second.

Worked example:
count_substring_xor_paths_budgeted('ab', ['a', 'b'], [1, 2], [[0, 1], [1, 0]], 0, [1], 2, 3) == 1

Here dist(0) = 1 and dist(1) = 0. The substring 'ab' reaches state 1, has xor 1 xor 2 = 3, and has minimal traversal length 2 + dist(1) = 2, so it is counted once.
'''

ENTRY = "count_substring_xor_paths_budgeted"


def brute(s, alphabet, weights, transitions, start, terminals, budget, xor_target):
    from collections import deque

    m = len(transitions)
    INF = 10 ** 9
    dist = [INF] * m
    q = deque(terminals)
    for t in terminals:
        dist[t] = 0
    while q:
        cur = q.popleft()
        for c in range(len(alphabet)):
            nxt = transitions[cur][c]
            if dist[nxt] > dist[cur] + 1:
                dist[nxt] = dist[cur] + 1
                q.append(nxt)

    char_index = {ch: i for i, ch in enumerate(alphabet)}
    weight = {ch: weights[i] for i, ch in enumerate(alphabet)}

    n = len(s)
    total = 0
    for i in range(n):
        state = start
        x = 0
        for j in range(i, n):
            ch = s[j]
            state = transitions[state][char_index[ch]]
            x ^= weight[ch]
            d = dist[state]
            if d != INF and (j - i + 1) + d <= budget and x == xor_target:
                total += 1
    return total


def gen_small(rng):
    cases = [
        ('', ['a'], [0], [[0]], 0, [0], 10, 0),
        ('a', ['a'], [5], [[0]], 0, [0], 0, 5),
        ('a', ['a'], [5], [[0]], 0, [0], 1, 5),
        ('aa', ['a'], [3], [[0]], 0, [0], 2, 0),
        ('ab', ['a', 'b'], [1, 2], [[0, 1], [1, 0]], 0, [1], 2, 3),
        ('ab', ['a', 'b'], [1, 2], [[0, 1], [1, 0]], 0, [], 5, 3),
        ('a', ['a'], [15], [[1], [1]], 0, [1], 1, 15),
        ('a', ['a'], [15], [[1], [1]], 0, [0], 1, 15),
        ('ab', ['a', 'b'], [0, 0], [[0, 0]], 0, [0], 2, 0),
        ('abc', ['a', 'b', 'c'], [1, 2, 4], [[0, 0, 0]], 0, [0], 3, 7),
        ('aaaa', ['a'], [1], [[0]], 0, [0], 2, 0),
        ('ab', ['a', 'b'], [8, 8], [[0, 0]], 0, [0], 2, 0),
        ('a', ['a'], [0], [[0]], 0, [0], 0, 0),
        ('aa', ['a'], [15], [[0]], 0, [0], 2, 0),
        ('ba', ['a', 'b'], [1, 2], [[0, 0]], 0, [0], 2, 3),
        ('ab', ['a', 'b'], [1, 2], [[1, 0], [0, 1]], 0, [1], 2, 3),
        ('aa', ['a'], [7], [[0]], 0, [0], 1, 7),
        ('ab', ['a', 'b'], [3, 5], [[0, 1], [1, 0]], 0, [1], 1, 3),
    ]

    def random_case():
        k = rng.choice([2, 3, 4])
        alphabet = [chr(ord('a') + i) for i in range(k)]
        m = rng.randint(1, 4)
        transitions = [[rng.randrange(m) for _ in range(k)] for _ in range(m)]
        start = rng.randrange(m)
        if rng.random() < 0.2:
            terminals = []
        else:
            terminals = [i for i in range(m) if rng.random() < 0.4]
        weights = [rng.randrange(16) for _ in range(k)]
        s = ''.join(rng.choice(alphabet) for _ in range(rng.randint(0, 6)))
        budget = rng.randint(0, 8)
        xor_target = rng.randrange(16)
        return (s, alphabet, weights, transitions, start, terminals, budget, xor_target)

    while len(cases) < 30:
        cases.append(random_case())
    return cases


def gen_large(rng):
    return [
        (
            'ab' * 2500,
            ['a', 'b', 'c', 'd'],
            [1, 2, 4, 8],
            [[1, 0, 0, 0], [1, 1, 1, 1]],
            0,
            [1],
            10,
            3,
        ),
        (
            'abcd' * 1250,
            ['a', 'b', 'c', 'd'],
            [1, 2, 4, 8],
            [[3, 3, 3, 3], [3, 3, 3, 3], [3, 3, 3, 3], [3, 3, 3, 3]],
            0,
            [3],
            20,
            15,
        ),
        (
            'a' * 5000,
            ['a', 'b', 'c', 'd'],
            [15, 0, 0, 0],
            [[1, 0, 0, 0], [1, 1, 1, 1]],
            0,
            [1],
            5,
            0,
        ),
    ]
