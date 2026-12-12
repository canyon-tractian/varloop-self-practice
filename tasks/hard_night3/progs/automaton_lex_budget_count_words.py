import random
import itertools

SPEC = '''
automaton_lex_budget_count_words(alphabet, transitions, start, accepting, forbidden, n, budget)

Count words of exactly length n over the given alphabet.

- alphabet: list of 2 to 4 digit strings, each a single character '0'..'9'. The digit code of a symbol is int(symbol).
- transitions: dict mapping (state, symbol) -> next_state. It is complete: every state in 0..len(states)-1 and every symbol appears exactly once.
- start: integer state.
- accepting: list of integer states.
- forbidden: list of strings, each length 1 or 2, over alphabet. A word is invalid if any forbidden string occurs as a substring.
- n: integer, 0 <= n <= 1000.
- budget: integer, 0 <= budget <= 15. The bitwise XOR of the digit codes of the word's letters must be <= budget.
- Return the number of valid words as an integer.

For n = 0, the empty word is valid iff start is in accepting and 0 <= budget.

Input limits: alphabet size 2-4, number of states 1-4, n up to 1000, budget up to 15, forbidden factors length 1-2. A solution must handle the largest sizes in about a second.

Worked example:
alphabet = ['0', '1']
transitions = {(0, '0'): 0, (0, '1'): 1, (1, '0'): 1, (1, '1'): 0}
start = 0
accepting = [0]
forbidden = []
n = 2
budget = 1
Valid words are '00' and '11', so the return value is 2.
'''

ENTRY = "automaton_lex_budget_count_words"


def brute(alphabet, transitions, start, accepting, forbidden, n, budget):
    count = 0
    for word in itertools.product(alphabet, repeat=n):
        s = ''.join(word)
        state = start
        ok = True
        for ch in s:
            state = transitions[(state, ch)]
        if state not in accepting:
            continue
        if any(f in s for f in forbidden):
            continue
        x = 0
        for ch in s:
            x ^= int(ch)
        if x <= budget:
            count += 1
    return count


def gen_small(rng):
    tuples = []

    tuples.append((['0', '1'], {(0, '0'): 0, (0, '1'): 1, (1, '0'): 1, (1, '1'): 0}, 0, [0], [], 0, 0))
    tuples.append((['0', '1'], {(0, '0'): 0, (0, '1'): 1, (1, '0'): 1, (1, '1'): 0}, 0, [0], [], 1, 0))
    tuples.append((['0', '1'], {(0, '0'): 0, (0, '1'): 1, (1, '0'): 1, (1, '1'): 0}, 0, [0], [], 2, 1))
    tuples.append((['0', '1'], {(0, '0'): 0, (0, '1'): 1, (1, '0'): 1, (1, '1'): 0}, 0, [0], ['1'], 2, 1))
    tuples.append((['0', '1'], {(0, '0'): 0, (0, '1'): 1, (1, '0'): 1, (1, '1'): 0}, 0, [0], ['11'], 2, 1))
    tuples.append((['0', '1'], {(0, '0'): 0, (0, '1'): 1, (1, '0'): 1, (1, '1'): 0}, 0, [0], ['00'], 2, 0))
    tuples.append((['0', '1', '2'], {(0, '0'): 0, (0, '1'): 1, (0, '2'): 2, (1, '0'): 1, (1, '1'): 2, (1, '2'): 0, (2, '0'): 2, (2, '1'): 0, (2, '2'): 1}, 0, [0, 2], ['12'], 3, 3))
    tuples.append((['0', '1'], {(0, '0'): 0, (0, '1'): 0, (1, '0'): 1, (1, '1'): 1}, 0, [1], [], 3, 15))
    tuples.append((['0', '1'], {(0, '0'): 1, (0, '1'): 0, (1, '0'): 0, (1, '1'): 1}, 1, [0], ['01', '10'], 2, 1))
    tuples.append((['0', '1'], {(0, '0'): 0, (0, '1'): 0, (1, '0'): 1, (1, '1'): 1}, 0, [], [], 2, 15))

    while len(tuples) < 30:
        a_size = rng.choice([2, 2, 3])
        alphabet = [str(i) for i in range(a_size)]
        s_size = rng.choice([1, 2, 3])
        states = list(range(s_size))
        transitions = {}
        for s in states:
            for ch in alphabet:
                transitions[(s, ch)] = rng.randrange(s_size)
        start = rng.randrange(s_size)
        accepting = [s for s in states if rng.random() < 0.5]
        forbidden = []
        for _ in range(rng.choice([0, 1, 2])):
            f_len = rng.choice([1, 2])
            forbidden.append(''.join(rng.choice(alphabet) for _ in range(f_len)))
        n = rng.choice([0, 1, 2, 3, 4])
        budget = rng.choice([0, 1, 2, 3, 7])
        tuples.append((alphabet, transitions, start, accepting, forbidden, n, budget))

    return tuples


def gen_large(rng):
    alphabet = ['0', '1', '2', '3']
    states = [0, 1, 2, 3]

    def trans(s, ch):
        return (s + int(ch)) % 4

    transitions = {(s, ch): trans(s, ch) for s in states for ch in alphabet}
    return [
        (alphabet, transitions, 0, [0], ['01', '23'], 1000, 15),
        (alphabet, transitions, 1, [1], ['12'], 1000, 7),
        (alphabet, transitions, 2, [2], ['00', '11'], 1000, 15),
    ]
