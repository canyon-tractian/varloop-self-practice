SPEC = '''
binary_automaton_shortest_common_word_xor(states_a, start_a, accept_a, trans_a, states_b, start_b, accept_b, trans_b)

Two deterministic binary finite automata are given. Alphabet is {'0', '1'}.

Input representation:
- states_a and states_b are positive integers.
- start_a and start_b are valid state indices.
- accept_a and accept_b are lists of bool of length states_a and states_b.
- trans_a and trans_b are lists of length states_a and states_b; trans_a[s] = [to_on_0, to_on_1], similarly for trans_b.

For a binary word w, its xor weight is the number of positions i such that w[i] == '1'.

Return the lexicographically smallest binary word w such that:
1. w is accepted by both automata;
2. |w| is minimal among all such words;
3. xor_weight(w) is minimal among words satisfying 1 and 2.

If no such word exists, return None. The empty word is considered: it is accepted by an automaton iff its start state is accepting. Lexicographic order uses '0' < '1'.

Input size limits: states_a, states_b <= 250; the answer length is at most 80; xor weight is at most 80. A correct solution must handle the largest generated cases in about a second.

Worked example:
binary_automaton_shortest_common_word_xor(
    2, 0, [False, True], [[1, 0], [1, 0]],
    3, 0, [False, True, False], [[2, 1], [1, 1], [2, 2]]
)
returns '10'. The first automaton accepts words ending in '0'; the second accepts words starting with '1'. The shortest common word has length 2 and xor weight 1, and the lexicographically smallest such word is '10'.
'''

ENTRY = "binary_automaton_shortest_common_word_xor"

def brute(states_a, start_a, accept_a, trans_a, states_b, start_b, accept_b, trans_b):
    for length in range(0, 11):
        best = None
        best_weight = None
        for bits in range(1 << length):
            if length == 0:
                w = ''
            else:
                w = format(bits, '0{}b'.format(length))
            s = start_a
            for ch in w:
                s = trans_a[s][1 if ch == '1' else 0]
            if not accept_a[s]:
                continue
            s = start_b
            for ch in w:
                s = trans_b[s][1 if ch == '1' else 0]
            if not accept_b[s]:
                continue
            weight = w.count('1')
            if best is None or weight < best_weight or (weight == best_weight and w < best):
                best = w
                best_weight = weight
        if best is not None:
            return best
    return None

def gen_small(rng):
    tuples = [
        (1, 0, [True], [[0, 0]], 1, 0, [True], [[0, 0]]),
        (3, 0, [False, True, False], [[1, 2], [1, 1], [2, 2]],
         3, 0, [False, True, False], [[2, 1], [1, 1], [2, 2]]),
        (3, 0, [False, True, False], [[2, 1], [2, 2], [2, 2]],
         3, 0, [False, True, False], [[2, 1], [2, 2], [2, 2]]),
        (7, 0, [False, False, False, False, True, False, False],
         [[1, 2], [3, 4], [4, 5], [6, 6], [6, 6], [6, 6], [6, 6]],
         7, 0, [False, False, False, False, True, False, False],
         [[1, 2], [3, 4], [4, 5], [6, 6], [6, 6], [6, 6], [6, 6]]),
        (1, 0, [True], [[0, 0]], 1, 0, [True], [[0, 0]]),
        (1, 0, [False], [[0, 0]], 1, 0, [False], [[0, 0]]),
        (2, 0, [False, True], [[1, 0], [1, 0]],
         3, 0, [False, True, False], [[2, 1], [1, 1], [2, 2]]),
    ]
    attempts = 0
    while len(tuples) < 30 and attempts < 3000:
        attempts += 1
        n = rng.choice([1, 2, 3])
        m = rng.choice([1, 2, 3])
        trans_a = [[rng.randint(0, n - 1), rng.randint(0, n - 1)] for _ in range(n)]
        trans_b = [[rng.randint(0, m - 1), rng.randint(0, m - 1)] for _ in range(m)]
        accept_a = [rng.random() < 0.4 for _ in range(n)]
        accept_b = [rng.random() < 0.4 for _ in range(m)]
        start_a = rng.randint(0, n - 1)
        start_b = rng.randint(0, m - 1)
        ans = brute(n, start_a, accept_a, trans_a, m, start_b, accept_b, trans_b)
        if ans is None or len(ans) <= 7:
            tuples.append((n, start_a, accept_a, trans_a, m, start_b, accept_b, trans_b))
    return tuples

def gen_large(rng):
    tuples = []
    for k in (40, 50, 60):
        n = 250
        m = 250
        trans_a = []
        for i in range(n):
            if i < k:
                trans_a.append([i + 1, i + 1])
            else:
                trans_a.append([n - 1, n - 1])
        trans_b = [row[:] for row in trans_a]
        accept_a = [False] * n
        accept_a[k] = True
        accept_b = [False] * m
        accept_b[k] = True
        tuples.append((n, 0, accept_a, trans_a, m, 0, accept_b, trans_b))
    return tuples
