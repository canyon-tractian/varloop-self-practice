import itertools

SPEC = '''
lexicographic_minimal_accepted_string_xor_boundary

Signature:
lexicographic_minimal_accepted_string_xor_boundary(states, start, accepting, transitions, labels, alphabet, xor_target, length)

What it must return:
- The lexicographically smallest string of exactly `length` symbols over `alphabet` that is accepted by the deterministic automaton and whose xor of the `labels` of its symbols equals `xor_target`.
- Return `None` if no such string exists.

Rules:
- `states` is a list of integer state ids.
- `start` is a state id.
- `accepting` is a list of state ids.
- `transitions` is a dict mapping `(state, symbol)` to the next state id. It is complete and deterministic: every state and every symbol has exactly one transition.
- `labels` is a dict mapping symbol to a nonnegative integer xor label.
- `alphabet` is a list of symbols in lexicographic order. String comparison compares symbols by their positions in `alphabet`.
- `xor_target` is a nonnegative integer.
- `length` is a nonnegative integer.
- All arguments and the return value are plain Python literals.

Input size limits:
- `len(states) <= 80`
- `len(alphabet) <= 2`
- `length <= 1000`
- `xor_target < 1024`
- every `labels[symbol] < 1024`
- The largest allowed cases must be solved in about a second.

Worked example:
states = [0, 1]
start = 0
accepting = [1]
transitions = {(0, 'a'): 1, (0, 'b'): 0, (1, 'a'): 0, (1, 'b'): 1}
labels = {'a': 1, 'b': 2}
alphabet = ['a', 'b']
xor_target = 3
length = 2

The lexicographically smallest candidate is 'aa', but it ends in state 0. The next candidate is 'ab': it ends in state 1 and 1 xor 2 = 3. Return 'ab'.
'''

ENTRY = "lexicographic_minimal_accepted_string_xor_boundary"

def brute(states, start, accepting, transitions, labels, alphabet, xor_target, length):
    accepting_set = set(accepting)
    for tup in itertools.product(alphabet, repeat=length):
        state = start
        xor = 0
        for symbol in tup:
            state = transitions[(state, symbol)]
            xor ^= labels[symbol]
        if state in accepting_set and xor == xor_target:
            return ''.join(tup)
    return None

def gen_small(rng):
    tuples = [
        ([0], 0, [0], {(0, '0'): 0, (0, '1'): 0}, {'0': 0, '1': 0}, ['0', '1'], 0, 0),
        ([0], 0, [1], {(0, '0'): 0, (0, '1'): 0}, {'0': 0, '1': 0}, ['0', '1'], 0, 0),
        ([0, 1], 0, [1], {(0, '0'): 1, (0, '1'): 0, (1, '0'): 0, (1, '1'): 1}, {'0': 1, '1': 2}, ['0', '1'], 3, 2),
        ([0, 1], 0, [0], {(0, '0'): 1, (0, '1'): 0, (1, '0'): 0, (1, '1'): 1}, {'0': 1, '1': 2}, ['0', '1'], 3, 2),
        ([0], 0, [0], {(0, '0'): 0, (0, '1'): 0}, {'0': 5, '1': 5}, ['0', '1'], 0, 2),
        ([0, 1], 0, [0, 1], {(0, '0'): 1, (0, '1'): 1, (1, '0'): 0, (1, '1'): 0}, {'0': 7, '1': 7}, ['0', '1'], 7, 1),
    ]
    for _ in range(25):
        state_count = rng.choice([1, 2, 3])
        states = list(range(state_count))
        alphabet = ['0', '1']
        transitions = {(state, symbol): rng.randrange(state_count) for state in states for symbol in alphabet}
        labels = {symbol: rng.randrange(4) for symbol in alphabet}
        accepting = [state for state in states if rng.random() < 0.5]
        if not accepting:
            accepting = [0]
        tuples.append((
            states,
            rng.randrange(state_count),
            accepting,
            transitions,
            labels,
            alphabet,
            rng.randrange(4),
            rng.choice([0, 1, 2, 3]),
        ))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        states = list(range(80))
        alphabet = ['0', '1']
        transitions = {(state, symbol): rng.randrange(80) for state in states for symbol in alphabet}
        labels = {symbol: rng.randrange(1024) for symbol in alphabet}
        accepting = [state for state in states if rng.random() < 0.3]
        if not accepting:
            accepting = [0]
        tuples.append((
            states,
            rng.randrange(80),
            accepting,
            transitions,
            labels,
            alphabet,
            rng.randrange(1024),
            1000,
        ))
    return tuples
