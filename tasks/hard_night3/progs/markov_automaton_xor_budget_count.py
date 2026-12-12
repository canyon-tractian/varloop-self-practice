import itertools

SPEC = '''
Count words over a small alphabet avoiding forbidden transitions while keeping xor-labeled state sum under budget.

Signature:
markov_automaton_xor_budget_count(alphabet, transitions, forbidden, labels, initial, length, budget)

Return value:
An integer: the number of words of length `length` over `alphabet` that satisfy all rules below.

Definitions:
- `alphabet` is a list of distinct integer symbols.
- `transitions` is a complete dictionary mapping `(state, symbol)` to the next state. Every state in `0 .. len(labels) - 1` and every symbol in `alphabet` has exactly one key.
- `forbidden` is a list of `(state, symbol)` pairs. Reading a forbidden symbol from that state makes the word invalid.
- `labels` is a list of nonnegative integers, one xor label per state.
- `initial` is the starting state.
- For a word `w = (a_1, ..., a_length)`, let `s_0 = initial` and `s_t = transitions[(s_{t-1}, a_t)]` for `t = 1 .. length`.
- The xor-labeled state sum is `labels[s_0] XOR labels[s_1] XOR ... XOR labels[s_length]`, where XOR is bitwise xor on nonnegative integers.
- The word is valid iff no transition `(s_{t-1}, a_t)` is in `forbidden`, and the xor-labeled state sum is less than or equal to `budget`.

Input limits:
- `1 <= len(alphabet) <= 3`
- `1 <= len(labels) <= 8`
- `0 <= length <= 2000`
- `0 <= budget <= 255`
- `0 <= labels[i] < 256`
- `0 <= initial < len(labels)`

A correct solution must handle the largest allowed inputs in about a second.

Worked example:
alphabet = [0, 1]
transitions = {(0, 0): 0, (0, 1): 1, (1, 0): 1, (1, 1): 0}
forbidden = []
labels = [1, 2]
initial = 0
length = 1
budget = 3

The two length-1 words are:
- (0,): states 0, 0; xor sum 1 XOR 1 = 0 <= 3.
- (1,): states 0, 1; xor sum 1 XOR 2 = 3 <= 3.

Return value: 2
'''

ENTRY = "markov_automaton_xor_budget_count"


def brute(alphabet, transitions, forbidden, labels, initial, length, budget):
    forbidden_set = set(forbidden)
    count = 0
    for word in itertools.product(alphabet, repeat=length):
        state = initial
        xor_sum = labels[state]
        valid = True
        for symbol in word:
            if (state, symbol) in forbidden_set:
                valid = False
                break
            state = transitions[(state, symbol)]
            xor_sum ^= labels[state]
        if valid and xor_sum <= budget:
            count += 1
    return count


def gen_small(rng):
    cases = [
        ([0], {(0, 0): 0}, [], [5], 0, 0, 10),
        ([0], {(0, 0): 0}, [], [5], 0, 0, 4),
        ([0], {(0, 0): 0}, [], [0], 0, 0, 0),
        ([0], {(0, 0): 0}, [], [3], 0, 1, 6),
        ([0, 1], {(0, 0): 0, (0, 1): 1, (1, 0): 1, (1, 1): 0}, [], [1, 2], 0, 1, 3),
        ([0, 1], {(0, 0): 0, (0, 1): 1, (1, 0): 1, (1, 1): 0}, [(0, 1)], [1, 2], 0, 1, 3),
        ([0, 1], {(0, 0): 0, (0, 1): 1, (1, 0): 1, (1, 1): 0}, [(0, 1)], [1, 2], 0, 1, 0),
        ([0, 1], {(0, 0): 0, (0, 1): 1, (1, 0): 1, (1, 1): 0}, [(0, 0)], [1, 2], 0, 1, 3),
        ([0, 1], {(0, 0): 0, (0, 1): 1, (1, 0): 1, (1, 1): 0}, [(0, 0), (0, 1)], [1, 2], 0, 1, 3),
        ([0, 1], {(0, 0): 0, (0, 1): 1, (1, 0): 1, (1, 1): 0}, [], [0, 0], 0, 2, 0),
        ([0, 1], {(0, 0): 0, (0, 1): 1, (1, 0): 1, (1, 1): 0}, [], [3, 5], 0, 1, 2),
        ([0, 1], {(0, 0): 0, (0, 1): 1, (1, 0): 1, (1, 1): 0}, [], [3, 5], 0, 1, 6),
        ([0, 1, 2], {(0, 0): 0, (0, 1): 1, (0, 2): 2, (1, 0): 1, (1, 1): 0, (1, 2): 2, (2, 0): 2, (2, 1): 1, (2, 2): 0}, [], [1, 2, 4], 0, 1, 7),
        ([0, 1, 2], {(0, 0): 0, (0, 1): 1, (0, 2): 2, (1, 0): 1, (1, 1): 0, (1, 2): 2, (2, 0): 2, (2, 1): 1, (2, 2): 0}, [(0, 2)], [1, 2, 4], 0, 1, 7),
        ([0, 1], {(0, 0): 1, (0, 1): 0, (1, 0): 0, (1, 1): 1}, [], [7, 7], 0, 2, 0),
    ]

    for _ in range(12):
        m = rng.choice([1, 2, 3])
        alphabet = list(range(m))
        n = rng.choice([1, 2, 3])
        labels = [rng.randint(0, 15) for _ in range(n)]
        transitions = {(state, symbol): rng.randrange(n) for state in range(n) for symbol in alphabet}
        forbidden = [(state, symbol) for state in range(n) for symbol in alphabet if rng.random() < 0.15]
        initial = rng.randrange(n)
        length = rng.choice([0, 1, 2, 3, 4])
        budget = rng.choice([0, 1, 3, 7, 15])
        cases.append((alphabet, transitions, forbidden, labels, initial, length, budget))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        alphabet = [0, 1, 2]
        n = 8
        labels = [rng.randrange(256) for _ in range(n)]
        transitions = {(state, symbol): rng.randrange(n) for state in range(n) for symbol in alphabet}
        forbidden = [(state, symbol) for state in range(n) for symbol in alphabet if rng.random() < 0.2]
        initial = rng.randrange(n)
        length = 2000
        budget = 255
        cases.append((alphabet, transitions, forbidden, labels, initial, length, budget))
    return cases
