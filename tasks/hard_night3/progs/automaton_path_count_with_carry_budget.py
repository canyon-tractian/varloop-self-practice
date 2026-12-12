import itertools

SPEC = '''
automaton_path_count_with_carry_budget(states, transitions, start, accept, max_len, budget)

Count digit strings of length at most max_len that are accepted by a deterministic automaton over the digit alphabet {0,...,9} and whose carry count is at most budget.

Arguments:
- states: integer n, the number of automaton states, 1 <= n <= 4.
- transitions: list of n lists, each of length 10. transitions[q][d] is the next state after state q reads digit d.
- start: integer state in [0, n).
- accept: list of states in [0, n) that are accepting.
- max_len: integer 0 <= max_len <= 50000.
- budget: integer 0 <= budget <= 2.

Carry count of a string s is the number of indices i with 0 <= i < len(s) - 1 such that int(s[i]) + int(s[i + 1]) >= 10.

Return the integer number of strings s over {0,...,9} with 0 <= len(s) <= max_len such that:
1. Reading s from start ends in a state in accept.
2. carry_count(s) <= budget.

The solution must handle the largest allowed sizes in about a second.

Worked example:
automaton_path_count_with_carry_budget(1, [[0] * 10], 0, [0], 2, 0) == 66

Reason: all strings are accepted. Length 0 contributes 1, length 1 contributes 10, and length 2 contributes the number of ordered digit pairs (a, b) with a + b < 10, namely 10 + 9 + ... + 1 = 55. Total 1 + 10 + 55 = 66.
'''

ENTRY = "automaton_path_count_with_carry_budget"


def brute(states, transitions, start, accept, max_len, budget):
    accept_set = set(accept)
    total = 0
    for length in range(0, max_len + 1):
        for tup in itertools.product("0123456789", repeat=length):
            s = "".join(tup)
            q = start
            for ch in s:
                q = transitions[q][int(ch)]
            if q not in accept_set:
                continue
            carry = 0
            for i in range(len(s) - 1):
                if int(s[i]) + int(s[i + 1]) >= 10:
                    carry += 1
            if carry <= budget:
                total += 1
    return total


def gen_small(rng):
    fixed = [
        (1, [[0] * 10], 0, [0], 0, 0),
        (1, [[0] * 10], 0, [0], 1, 0),
        (1, [[0] * 10], 0, [0], 2, 0),
        (1, [[0] * 10], 0, [0], 2, 1),
        (1, [[0] * 10], 0, [0], 3, 0),
        (1, [[0] * 10], 0, [0], 4, 0),
        (1, [[0] * 10], 0, [0], 4, 2),
        (2, [[1] * 10, [1] * 10], 0, [1], 1, 0),
        (2, [[1] * 10, [1] * 10], 0, [1], 2, 0),
        (2, [[0] * 10, [1] * 10], 0, [0, 1], 2, 5),
        (2, [[0] * 10, [0] * 10], 1, [0], 2, 0),
        (2, [[1] * 10, [0] * 10], 0, [0], 2, 0),
        (2, [[0] * 10, [0] * 10], 0, [1], 0, 0),
        (2, [[0] * 10, [0] * 10], 1, [1], 0, 0),
        (2, [[1] * 10, [1] * 10], 0, [0], 2, 0),
        (2, [[1] * 10, [1] * 10], 0, [0], 2, 2),
        (2, [[0] * 10, [1] * 10], 0, [0], 3, 1),
        (3, [[0, 1, 2, 0, 1, 2, 0, 1, 2, 0],
             [2, 0, 1, 2, 0, 1, 2, 0, 1, 2],
             [1, 2, 0, 1, 2, 0, 1, 2, 0, 1]],
         0, [2], 2, 1),
        (3, [[0, 1, 2, 0, 1, 2, 0, 1, 2, 0],
             [0, 1, 2, 0, 1, 2, 0, 1, 2, 0],
             [0, 1, 2, 0, 1, 2, 0, 1, 2, 0]],
         1, [0, 2], 3, 2),
        (2, [[0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
             [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]],
         0, [1], 2, 2),
    ]
    out = list(fixed)
    for _ in range(20):
        states = rng.randint(1, 3)
        transitions = [[rng.randrange(states) for _ in range(10)] for _ in range(states)]
        start = rng.randrange(states)
        accept = [rng.randrange(states)]
        max_len = rng.randint(0, 3)
        budget = rng.randint(0, 2)
        out.append((states, transitions, start, accept, max_len, budget))
    return out


def gen_large(rng):
    out = []
    for _ in range(3):
        states = 4
        transitions = [[rng.randrange(states) for _ in range(10)] for _ in range(states)]
        start = rng.randrange(states)
        accept = [rng.randrange(states)]
        out.append((states, transitions, start, accept, 50000, 2))
    return out
