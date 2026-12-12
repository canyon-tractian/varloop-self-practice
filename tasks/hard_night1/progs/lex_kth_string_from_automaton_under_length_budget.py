SPEC = '''
lex_kth_string_from_automaton_under_length_budget(n, transitions, accepting, start, length_budget, k)

Return the lexicographically kth string accepted by a deterministic finite automaton, where only strings of length at most length_budget are considered.

Alphabet: '0' and '1', with '0' sorting before '1'.
Lexicographic order: compare strings character by character; if one string is a prefix of another, the shorter string is smaller. Example order: '' < '0' < '00' < '01' < '1' < '10' < '11'.

Input:
- n: number of states, an integer from 1 to 300.
- transitions: list of length n; transitions[s] is a list of two integers, the next state on '0' and on '1'.
- accepting: list of state indices that are accepting.
- start: initial state index.
- length_budget: maximum allowed string length, an integer from 0 to 5000.
- k: positive integer from 1 to 10**18.

The empty string is considered when length_budget is at least 0. A string is accepted iff following its symbols from start ends in a state listed in accepting.

Return the kth accepted string in lexicographic order, or None if fewer than k accepted strings exist.

Input limits: 1 <= n <= 300, 0 <= start < n, accepting is a subset of range(n), 0 <= length_budget <= 5000, and 1 <= k <= 10**18. A correct solution must handle the largest sizes in about a second.

Worked example:
lex_kth_string_from_automaton_under_length_budget(2, [[0, 1], [1, 1]], [1], 0, 2, 2) == '10'
'''

ENTRY = "lex_kth_string_from_automaton_under_length_budget"


def brute(n, transitions, accepting, start, length_budget, k):
    acc = set(accepting)
    accepted = []
    for m in range(length_budget + 1):
        if m == 0:
            candidates = [""]
        else:
            candidates = [bin(i)[2:].zfill(m) for i in range(1 << m)]
        for s in candidates:
            state = start
            for ch in s:
                state = transitions[state][1 if ch == "1" else 0]
            if state in acc:
                accepted.append(s)
    accepted.sort()
    if k < 1 or k > len(accepted):
        return None
    return accepted[k - 1]


def gen_small(rng):
    cases = [
        (1, [[0, 0]], [], 0, 0, 1),
        (1, [[0, 0]], [0], 0, 0, 1),
        (1, [[0, 0]], [0], 0, 0, 2),
        (2, [[0, 1], [1, 1]], [1], 0, 2, 2),
        (2, [[0, 1], [1, 1]], [1], 0, 2, 3),
        (2, [[0, 1], [1, 1]], [1], 0, 2, 4),
        (2, [[0, 0], [1, 1]], [0], 0, 1, 1),
        (2, [[0, 0], [1, 1]], [0], 0, 1, 2),
        (2, [[0, 0], [1, 1]], [0], 0, 1, 3),
        (2, [[1, 0], [0, 1]], [0], 0, 0, 1),
        (2, [[1, 0], [0, 1]], [1], 0, 0, 1),
        (2, [[0, 1], [0, 1]], [0, 1], 0, 1, 1),
        (2, [[0, 1], [0, 1]], [0, 1], 0, 1, 3),
        (2, [[0, 1], [0, 1]], [0, 1], 0, 1, 4),
        (3, [[0, 1], [1, 2], [2, 2]], [2], 0, 2, 1),
        (3, [[0, 1], [1, 2], [2, 2]], [2], 0, 2, 5),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 4)
        transitions = [[rng.randint(0, n - 1), rng.randint(0, n - 1)] for _ in range(n)]
        accepting = [i for i in range(n) if rng.random() < 0.4]
        start = rng.randint(0, n - 1)
        length_budget = rng.randint(0, 3)
        k = rng.randint(1, 8)
        cases.append((n, transitions, accepting, start, length_budget, k))
    return cases[:30]


def gen_large(rng):
    n = 300
    transitions = [[(i + 1) % n, (i + 2) % n] for i in range(n)]
    accepting = [n - 1]
    start = 0
    length_budget = 5000
    ks = [1, 10 ** 12, 10 ** 18]
    return [(n, transitions, accepting, start, length_budget, k) for k in ks]
