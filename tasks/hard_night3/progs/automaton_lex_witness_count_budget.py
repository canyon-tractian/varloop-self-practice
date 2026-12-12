SPEC = '''automaton_lex_witness_count_budget(n_states, start, accepting, alphabet, transitions, L, bound, reset_symbol, reset_budget) -> int

You are given a deterministic automaton with states 0..n_states-1, start state `start`, accepting states listed in `accepting`, a sorted alphabet `alphabet`, and a complete transition dict `transitions` whose keys are `(state, symbol)` and whose values are states. `reset_symbol` is one symbol in `alphabet`.

Count strings `w` over `alphabet` such that:
1. `len(w) <= L`.
2. Reading `w` from `start` ends in a state in `accepting`.
3. `w` is lexicographically below `bound`. Lexicographic order uses the order of `alphabet`; if one string is a prefix of the other, the shorter string is smaller.
4. The number of occurrences of `reset_symbol` in `w` is at most `reset_budget`.

Return the count as an integer.

Limits: 1 <= n_states <= 6, 2 <= len(alphabet) <= 3, 0 <= L <= 80, 0 <= reset_budget <= 3, len(bound) <= 80, and `bound` is over `alphabet`. The three largest cases must finish in about a second.

Worked example:
automaton_lex_witness_count_budget(2, 0, [1], ['a', 'b'], {(0, 'a'): 1, (0, 'b'): 0, (1, 'a'): 1, (1, 'b'): 0}, 2, 'b', 'b', 0)
returns 2: the accepted strings are 'a' and 'aa'.'''

ENTRY = "automaton_lex_witness_count_budget"

def brute(n_states, start, accepting, alphabet, transitions, L, bound, reset_symbol, reset_budget):
    def lex_lt(w, b):
        order = {ch: i for i, ch in enumerate(alphabet)}
        for x, y in zip(w, b):
            if order[x] != order[y]:
                return order[x] < order[y]
        return len(w) < len(b)

    acc = set(accepting)
    total = 0
    for length in range(0, L + 1):
        for tup in itertools.product(alphabet, repeat=length):
            w = ''.join(tup)
            if not lex_lt(w, bound):
                continue
            if w.count(reset_symbol) > reset_budget:
                continue
            state = start
            for ch in w:
                state = transitions[(state, ch)]
            if state in acc:
                total += 1
    return total

def gen_small(rng):
    T2 = {(0, 'a'): 1, (0, 'b'): 0, (1, 'a'): 1, (1, 'b'): 0}
    T3 = {(0, 'a'): 1, (0, 'b'): 0, (1, 'a'): 2, (1, 'b'): 0, (2, 'a'): 0, (2, 'b'): 1}
    T3a = {(0, 'a'): 1, (0, 'b'): 2, (1, 'a'): 0, (1, 'b'): 1, (2, 'a'): 1, (2, 'b'): 0}
    T3c = {(0, 'a'): 1, (0, 'b'): 2, (0, 'c'): 0,
           (1, 'a'): 0, (1, 'b'): 1, (1, 'c'): 2,
           (2, 'a'): 2, (2, 'b'): 0, (2, 'c'): 1}
    return [
        (2, 0, [1], ['a', 'b'], T2, 0, 'a', 'b', 0),
        (2, 0, [0], ['a', 'b'], T2, 0, '', 'b', 0),
        (2, 0, [1], ['a', 'b'], T2, 1, 'b', 'b', 0),
        (2, 0, [1], ['a', 'b'], T2, 2, 'b', 'b', 0),
        (2, 0, [1], ['a', 'b'], T2, 2, 'aa', 'b', 0),
        (2, 0, [1], ['a', 'b'], T2, 2, 'aa', 'b', 1),
        (2, 0, [1], ['a', 'b'], T2, 3, 'ab', 'b', 1),
        (2, 0, [0], ['a', 'b'], T2, 2, 'b', 'b', 1),
        (2, 1, [1], ['a', 'b'], T2, 2, 'b', 'b', 0),
        (2, 1, [0], ['a', 'b'], T2, 2, 'b', 'b', 0),
        (3, 0, [1], ['a', 'b'], T3, 2, 'b', 'b', 0),
        (3, 0, [2], ['a', 'b'], T3, 2, 'b', 'b', 1),
        (3, 0, [0], ['a', 'b'], T3, 2, 'b', 'b', 2),
        (3, 0, [1], ['a', 'b'], T3a, 2, 'b', 'b', 1),
        (3, 0, [1], ['a', 'b'], T3a, 3, 'ba', 'b', 1),
        (3, 0, [2], ['a', 'b'], T3a, 2, 'a', 'b', 0),
        (3, 0, [1], ['a', 'b', 'c'], T3c, 2, 'b', 'c', 1),
        (3, 0, [2], ['a', 'b', 'c'], T3c, 2, 'b', 'c', 0),
        (3, 0, [1], ['a', 'b', 'c'], T3c, 3, 'bc', 'c', 2),
        (3, 0, [0], ['a', 'b', 'c'], T3c, 2, 'c', 'c', 0),
        (2, 0, [1], ['a', 'b'], T2, 1, 'a', 'a', 0),
        (2, 0, [1], ['a', 'b'], T2, 2, 'b', 'a', 1),
        (2, 0, [1], ['a', 'b'], T2, 2, 'b', 'a', 2),
        (3, 0, [1], ['a', 'b'], T3, 1, 'a', 'a', 1),
        (3, 0, [1], ['a', 'b'], T3, 2, 'a', 'a', 1),
        (2, 0, [1], ['a', 'b'], T2, 0, 'a', 'a', 0),
        (2, 0, [1], ['a', 'b'], T2, 2, 'a', 'b', 0),
        (3, 0, [1], ['a', 'b', 'c'], T3c, 1, 'b', 'b', 0),
    ]

def gen_large(rng):
    alphabet = ['a', 'b', 'c']
    T6 = {(q, ch): (q + i + 1) % 6 for q in range(6) for i, ch in enumerate(alphabet)}
    return [
        (6, 0, [5], alphabet, T6, 80, 'c' * 80, 'c', 3),
        (6, 0, [0], alphabet, T6, 80, 'b' * 80, 'b', 3),
        (6, 0, [3], alphabet, T6, 80, 'a' * 80, 'a', 3),
    ]
