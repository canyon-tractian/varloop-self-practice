import itertools

SPEC = '''
prefix_carry_lex_min_under_xor(n, automaton, target)

Return the lexicographically smallest decimal string s of length exactly n that is valid, or None if no such string exists.

Definitions:
- Digits are '0'..'9'. Lexicographic order compares digit strings left to right.
- automaton = (start, accept, trans), where start is an integer state id, accept is a list of state ids, and trans is a list of length S (number of states). Each trans[state] is a list of length 10. trans[state][digit] = (next_state, carry), where carry is 0 or 1.
- Simulate the automaton from start over s. After all digits, the state must be in accept and the final carry must be 0.
- Let p_i be the XOR of the first i digits of s, as integers. The prefix XOR of s is p_1 XOR p_2 XOR ... XOR p_n. Validity requires prefix XOR == target.
- For n = 0, the empty string is valid iff start is in accept, carry is 0, and target == 0.

Input limits: 0 <= n <= 1000, number of states <= 4, target is an integer from 0 to 15, digits are 0-9. The largest allowed inputs must be handled in about a second.

Worked example:
n = 2, automaton = (0, [0], [[(0, 0) for _ in range(10)]]), target = 1.
The prefix XOR is d1 XOR (d1 XOR d2) = d2, so d2 must be 1. The lexicographically smallest choice is d1 = 0, d2 = 1, returning '01'.
'''

ENTRY = "prefix_carry_lex_min_under_xor"


def brute(n, automaton, target):
    start, accept, trans = automaton
    for tup in itertools.product('0123456789', repeat=n):
        state = start
        carry = 0
        prefix = 0
        prefix_xor = 0
        for ch in tup:
            d = ord(ch) - 48
            prefix ^= d
            prefix_xor ^= prefix
            state, carry = trans[state][d]
        if state in accept and carry == 0 and prefix_xor == target:
            return ''.join(tup)
    return None


def gen_small(rng):
    trivial = (0, [0], [[(0, 0) for _ in range(10)]])
    fixed = [
        (0, trivial, 0),
        (0, trivial, 1),
        (1, trivial, 0),
        (1, trivial, 9),
        (1, trivial, 15),
        (2, trivial, 0),
        (2, trivial, 1),
        (2, trivial, 9),
        (2, trivial, 10),
        (3, trivial, 0),
        (3, trivial, 1),
        (3, trivial, 9),
        (4, trivial, 0),
        (4, trivial, 1),
        (4, trivial, 15),
        (2, (0, [0], [[(1, 0) for _ in range(10)]]), 0),
        (3, (0, [0, 1], [[(0, 0) for _ in range(10)], [(1, 0) for _ in range(10)]]), 0),
        (3, (1, [1], [[(1, 0) for _ in range(10)], [(0, 0) for _ in range(10)]]), 0),
        (4, (0, [0], [[(0, 1) for _ in range(10)]]), 0),
        (4, (0, [0], [[(0, 0) for _ in range(10)]]), 15),
    ]
    tuples = list(fixed)
    while len(tuples) < 25:
        n = rng.randint(0, 3)
        states = rng.randint(2, 3)
        trans = [
            [(rng.randint(0, states - 1), rng.randint(0, 1)) for _ in range(10)]
            for _ in range(states)
        ]
        start = rng.randint(0, states - 1)
        accept = [s for s in range(states) if rng.random() < 0.5]
        if not accept:
            accept = [start]
        target = rng.randint(0, 15)
        tuples.append((n, (start, accept, trans), target))
    return tuples


def gen_large(rng):
    trans = []
    for state in (0, 1):
        row = []
        for d in range(10):
            carry = 1 if d >= 5 else 0
            next_state = state ^ (1 if d % 2 else 0)
            row.append((next_state, carry))
        trans.append(row)
    automaton = (0, [0], trans)
    return [
        (1000, automaton, 0),
        (1000, automaton, 2),
        (1000, automaton, 6),
    ]
