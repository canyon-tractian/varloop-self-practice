import itertools

SPEC = '''
automaton_xor_budget_path_count(states, start, accepting, alphabet, transitions, length, budget)

Count words w of exactly `length` symbols over `alphabet`.

Definitions:
- `states` is the number of automaton states, numbered `0 .. states - 1`.
- `start` is the initial state.
- `accepting` is a list of accepting states.
- `alphabet` is a list of distinct nonnegative integer symbols.
- `transitions[q][i]` is the next state when state `q` reads `alphabet[i]`.
- `length` is a nonnegative integer.
- `budget` is a nonnegative integer.

For a word `w = (a_1, ..., a_length)`, set `x_0 = 0` and `q_0 = start`. For `i = 1 .. length`, let `x_i = x_{i-1} XOR a_i` and `q_i = transitions[q_{i-1}][index of a_i in alphabet]`. The word is valid iff `x_i <= budget` for every `i` from `1` to `length` and `q_length` is in `accepting`. Return the exact integer count of valid words.

Input size limits:
- `1 <= states <= 40`
- `1 <= len(alphabet) <= 3`
- `0 <= length <= 500`
- `0 <= budget <= 1023`
- `0 <= symbol <= 2^20 - 1`
- `transitions` is a valid `states x len(alphabet)` matrix of state indices.

The largest allowed inputs must be solved in about one second.

Worked example:
`automaton_xor_budget_path_count(2, 0, [1], [1, 2], [[1, 1], [1, 1]], 2, 3)` returns `4`.
'''

ENTRY = "automaton_xor_budget_path_count"

def brute(states, start, accepting, alphabet, transitions, length, budget):
    count = 0
    for word in itertools.product(alphabet, repeat=length):
        x = 0
        q = start
        ok = True
        for symbol in word:
            x = x ^ symbol
            if x > budget:
                ok = False
                break
            q = transitions[q][alphabet.index(symbol)]
        if ok and q in accepting:
            count += 1
    return count

def gen_small(rng):
    tuples = [
        (1, 0, [0], [0], [[0]], 0, 0),
        (1, 0, [], [0], [[0]], 0, 0),
        (1, 0, [0], [5], [[0]], 1, 0),
        (1, 0, [0], [0], [[0]], 1, 0),
        (2, 0, [1], [1], [[1], [1]], 1, 1),
        (2, 0, [0], [1], [[1], [1]], 1, 1),
        (2, 0, [1], [1, 2], [[1, 1], [1, 1]], 2, 3),
        (2, 0, [1], [1, 2], [[1, 1], [1, 1]], 2, 1),
        (3, 0, [2], [3], [[1], [2], [2]], 2, 3),
        (2, 1, [0], [1], [[0], [0]], 1, 5),
        (2, 0, [0], [1], [[1], [0]], 1, 0),
        (2, 0, [1], [2], [[1], [1]], 1, 2),
        (2, 0, [1], [2], [[1], [1]], 1, 1),
        (1, 0, [0], [7], [[0]], 3, 0),
        (2, 0, [1], [4, 8], [[1, 1], [1, 1]], 2, 12),
        (2, 0, [1], [4, 8], [[1, 1], [1, 1]], 2, 11),
        (3, 0, [2], [1, 2, 3], [[1, 2, 2], [2, 2, 2], [2, 2, 2]], 2, 3),
        (2, 0, [1], [0, 1], [[1, 1], [1, 1]], 2, 1),
        (2, 0, [1], [0, 1], [[1, 1], [1, 1]], 2, 0),
        (2, 0, [1], [2, 3], [[1, 1], [1, 1]], 2, 3),
        (2, 0, [1], [2, 3], [[1, 1], [1, 1]], 2, 1),
    ]
    for _ in range(20):
        m = rng.randint(1, 3)
        k = rng.randint(1, 2)
        length = rng.randint(0, 3)
        budget = rng.randint(0, 3)
        alphabet = [rng.randint(0, 3) for _ in range(k)]
        transitions = [[rng.randint(0, m - 1) for _ in range(k)] for _ in range(m)]
        start = rng.randint(0, m - 1)
        accepting = [s for s in range(m) if rng.random() < 0.4]
        tuples.append((m, start, accepting, alphabet, transitions, length, budget))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        states = 40
        k = 3
        length = 500
        budget = 1023
        alphabet = [rng.randint(0, (1 << 20) - 1) for _ in range(k)]
        transitions = [[rng.randint(0, states - 1) for _ in range(k)] for _ in range(states)]
        start = 0
        accepting = sorted(rng.sample(range(states), 3))
        tuples.append((states, start, accepting, alphabet, transitions, length, budget))
    return tuples
