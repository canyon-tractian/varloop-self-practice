import itertools

SPEC = '''automaton_bounded_lex_minimum_string(alphabet_size, states, initial, accepting, transitions, max_length, rank_limit)

Symbols are the strings '0', '1', ..., str(alphabet_size - 1). Lexicographic order compares symbols by their character order; a string that is a prefix of another string is smaller.

rank(s) is the sum of int(ch) for ch in s. A string s is accepted by the deterministic automaton when, starting from state `initial`, reading each symbol ch moves to `transitions[state][int(ch)]`, and the final state is in `accepting`.

Return the lexicographically smallest string s such that len(s) <= max_length, rank(s) <= rank_limit, and s is accepted. If no such string exists, return "".

Input limits: alphabet_size is 2..4, states is 1..8, initial is 0..states-1, accepting is a list of state indices possibly empty, transitions is a list of length states whose entries are lists of length alphabet_size with values 0..states-1, max_length is 0..60, and rank_limit is 0..200. The largest allowed inputs must be handled in about a second.

Worked example:
automaton_bounded_lex_minimum_string(2, 3, 0, [2], [[1, 0], [2, 2], [2, 2]], 2, 2)
returns "00".
'''

ENTRY = "automaton_bounded_lex_minimum_string"


def brute(alphabet_size, states, initial, accepting, transitions, max_length, rank_limit):
    symbols = [str(i) for i in range(alphabet_size)]
    acc = set(accepting)
    strings = []
    for length in range(0, max_length + 1):
        for tup in itertools.product(symbols, repeat=length):
            strings.append("".join(tup))
    strings.sort()
    for s in strings:
        if sum(int(ch) for ch in s) > rank_limit:
            continue
        state = initial
        for ch in s:
            state = transitions[state][int(ch)]
        if state in acc:
            return s
    return ""


def gen_small(rng):
    cases = [
        (2, 1, 0, [0], [[0]], 0, 0),
        (2, 2, 0, [1], [[0, 0], [1, 1]], 0, 0),
        (2, 2, 0, [1], [[1, 0], [1, 1]], 1, 0),
        (2, 2, 0, [1], [[1, 1], [1, 1]], 1, 0),
        (2, 2, 0, [1], [[0, 1], [1, 1]], 1, 0),
        (2, 2, 0, [1], [[0, 1], [1, 1]], 1, 1),
        (3, 2, 0, [1], [[1, 1, 1], [1, 1, 1]], 1, 0),
        (3, 2, 0, [1], [[0, 0, 1], [1, 1, 1]], 1, 0),
        (3, 2, 0, [1], [[0, 0, 1], [1, 1, 1]], 1, 2),
        (2, 3, 0, [2], [[1, 0], [2, 2], [2, 2]], 2, 2),
        (2, 3, 0, [2], [[1, 0], [2, 2], [2, 2]], 2, 0),
        (2, 3, 0, [2], [[1, 0], [2, 2], [2, 2]], 1, 2),
        (2, 2, 1, [1], [[1, 1], [1, 1]], 1, 0),
        (2, 2, 0, [0], [[0, 0], [1, 1]], 1, 0),
    ]
    for _ in range(13):
        k = rng.choice([2, 3])
        n = rng.randint(1, 3)
        initial = rng.randrange(n)
        accepting = [i for i in range(n) if rng.random() < 0.5]
        transitions = [[rng.randrange(n) for _ in range(k)] for _ in range(n)]
        max_length = rng.randint(0, 3)
        rank_limit = rng.randint(0, 6)
        cases.append((k, n, initial, accepting, transitions, max_length, rank_limit))
    return cases


def gen_large(rng):
    trans1 = [
        [0, 0, 0, 1],
        [7, 1, 1, 1],
        [2, 2, 2, 2],
        [3, 3, 3, 3],
        [4, 4, 4, 4],
        [5, 5, 5, 5],
        [6, 6, 6, 6],
        [7, 7, 7, 7],
    ]
    trans3 = [[i, i, i, i] for i in range(8)]
    return [
        (4, 8, 0, [7], trans1, 60, 100),
        (4, 8, 0, [7], trans1, 60, 150),
        (4, 8, 0, [7], trans3, 60, 100),
    ]
