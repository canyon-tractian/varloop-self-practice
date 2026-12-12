import random
import itertools

SPEC = '''
automaton_xor_count_under_depth_limit(n_states, start, transitions, safe, depth, query)

Count binary words of length 0 through depth inclusive whose xor label equals query and whose automaton path stays in the safe subset.

Arguments:
- n_states: int, 1 <= n_states <= 200.
- start: int in [0, n_states - 1].
- transitions: list of n_states lists, each of length 2. transitions[s][b] is the next state after state s and bit b.
- safe: list of state indices that are allowed. The start state and every reached state must be in safe.
- depth: int, 0 <= depth <= 1000.
- query: int, 0 <= query <= 15.

For a word w = b_0 b_1 ... b_{L-1}, its xor label is a 4-bit integer: bit r of the label is the parity of the bits b_i whose index i satisfies i % 4 == r. The empty word has label 0.

The automaton path starts at start. For each bit b, the next state is transitions[current][b]. The path is valid only if every visited state, including start and the state after each bit, is in safe.

Return the number of valid words of length 0 through depth whose label equals query.

Input size limits: n_states up to 200, depth up to 1000, query up to 15. A correct solution must handle the largest sizes in about one second.

Worked example:
automaton_xor_count_under_depth_limit(2, 0, [[0, 1], [1, 0]], [0, 1], 2, 1) == 2
'''

ENTRY = "automaton_xor_count_under_depth_limit"

def brute(n_states, start, transitions, safe, depth, query):
    safe_set = set(safe)
    total = 0
    for length in range(0, depth + 1):
        for bits in itertools.product((0, 1), repeat=length):
            label = 0
            for i, b in enumerate(bits):
                if b:
                    label ^= (1 << (i % 4))
            if label != query:
                continue
            state = start
            ok = state in safe_set
            if ok:
                for b in bits:
                    state = transitions[state][b]
                    if state not in safe_set:
                        ok = False
                        break
            if ok:
                total += 1
    return total

def gen_small(rng):
    tuples = [
        (1, 0, [[0, 0]], [0], 0, 0),
        (1, 0, [[0, 0]], [0], 0, 1),
        (1, 0, [[0, 0]], [], 0, 0),
        (1, 0, [[0, 0]], [0], 1, 0),
        (1, 0, [[0, 0]], [0], 1, 1),
        (2, 0, [[0, 1], [1, 0]], [0, 1], 2, 1),
        (2, 0, [[0, 1], [1, 0]], [0], 2, 1),
        (2, 0, [[0, 1], [1, 0]], [1], 2, 1),
        (3, 2, [[0, 1], [2, 0], [1, 2]], [0, 2], 3, 15),
        (2, 1, [[1, 0], [0, 1]], [1], 4, 0),
        (1, 0, [[0, 0]], [0], 4, 15),
        (4, 3, [[0, 1], [1, 2], [2, 3], [3, 0]], [3], 2, 7),
    ]
    while len(tuples) < 30:
        n = rng.randint(1, 3)
        start = rng.randint(0, n - 1)
        transitions = [[rng.randint(0, n - 1), rng.randint(0, n - 1)] for _ in range(n)]
        safe = [s for s in range(n) if rng.random() < 0.7]
        depth = rng.randint(0, 3)
        query = rng.randint(0, 15)
        tuples.append((n, start, transitions, safe, depth, query))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 200
        start = 0
        transitions = [[rng.randint(0, n - 1), rng.randint(0, n - 1)] for _ in range(n)]
        safe = [s for s in range(n) if s == start or rng.random() < 0.5]
        depth = 1000
        query = rng.randint(0, 15)
        tuples.append((n, start, transitions, safe, depth, query))
    return tuples
