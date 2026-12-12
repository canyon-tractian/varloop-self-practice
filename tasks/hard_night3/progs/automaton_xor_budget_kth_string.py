SPEC = '''
automaton_xor_budget_kth_string(states, start, accepting, transitions, L, budget, k)

Return the kth lexicographic binary string, 1-based, among all strings s over {'0','1'} of length 0..L that are accepted by the given deterministic automaton and satisfy xor_value(s) <= budget.

Automaton:
- states is the number of states, an integer from 1 to 8.
- start is a state index in [0, states-1].
- accepting is a list of accepting state indices.
- transitions is a list of states lists, each of length 2: transitions[state][bit] is the next state after reading bit 0 or 1.

String order:
- First by length ascending.
- Then by binary lexicographic order, with '0' < '1'.
- The empty string has length 0 and is ordered first.

XOR value:
- For s = s_1...s_n, let p_i be the integer formed by the first i bits of s, interpreted in binary.
- xor_value(s) = p_1 XOR p_2 XOR ... XOR p_n.
- xor_value('') = 0.

Acceptance:
- Reading s from start through transitions ends in a state in accepting.

Return:
- The kth accepted string in the order above.
- If k is not a positive integer, or k is larger than the number of accepted strings, return ''.

Input limits:
- L is from 0 to 60.
- states is from 1 to 8.
- budget is a nonnegative integer up to 2^61.
- k is a positive integer up to 2^61 - 1.
- The solution must handle the largest inputs in about one second.

Worked example:
automaton_xor_budget_kth_string(2, 0, [1], [[0, 1], [1, 0]], 2, 1, 2)
returns '01'.
'''

ENTRY = "automaton_xor_budget_kth_string"

def brute(states, start, accepting, transitions, L, budget, k):
    acc = set(accepting)
    accepted = []
    for n in range(L + 1):
        for x in range(1 << n):
            s = format(x, '0{}b'.format(n)) if n else ''
            st = start
            prefix = 0
            xorv = 0
            for ch in s:
                b = 1 if ch == '1' else 0
                prefix = (prefix << 1) | b
                xorv ^= prefix
                st = transitions[st][b]
            if st in acc and xorv <= budget:
                accepted.append(s)
    if not isinstance(k, int) or k < 1 or k > len(accepted):
        return ''
    return accepted[k - 1]

def gen_small(rng):
    tuples = [
        (1, 0, [0], [[0, 0]], 0, 0, 1),
        (1, 0, [], [[0, 0]], 0, 0, 1),
        (1, 0, [0], [[0, 0]], 1, 0, 1),
        (1, 0, [0], [[0, 0]], 1, 0, 2),
        (1, 0, [0], [[0, 0]], 1, 0, 3),
        (2, 0, [1], [[0, 1], [1, 0]], 2, 1, 2),
        (2, 0, [1], [[0, 1], [1, 0]], 2, 1, 3),
        (2, 0, [1], [[0, 1], [1, 0]], 2, 2, 3),
        (3, 2, [0, 2], [[1, 0], [2, 1], [0, 2]], 2, 3, 4),
        (3, 1, [1], [[0, 2], [2, 0], [1, 1]], 3, 4, 5),
    ]
    for _ in range(30):
        L = rng.randint(0, 3)
        states = rng.randint(1, 3)
        start = rng.randrange(states)
        accepting = [i for i in range(states) if rng.random() < 0.5]
        transitions = [[rng.randrange(states), rng.randrange(states)] for _ in range(states)]
        budget = rng.randint(0, 5)
        k = rng.randint(1, 20)
        tuples.append((states, start, accepting, transitions, L, budget, k))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        L = 60
        states = rng.choice([2, 3, 4])
        start = 0
        accepting = list(range(states))
        transitions = [[rng.randrange(states), rng.randrange(states)] for _ in range(states)]
        budget = 1 << L
        k = (1 << (L + 1)) - 1
        tuples.append((states, start, accepting, transitions, L, budget, k))
    return tuples
