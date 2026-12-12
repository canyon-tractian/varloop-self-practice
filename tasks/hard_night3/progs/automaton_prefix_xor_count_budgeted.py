import itertools
import random

SPEC = '''
automaton_prefix_xor_count_budgeted(n, start, accepting, transitions, alphabet, length_budget, modulus, target)

Given a deterministic finite automaton with states 0..n-1:
- start is the initial state.
- accepting is a list of accepting states.
- transitions[state][symbol] is the next state after reading symbol.
- alphabet is a list of symbols.
- length_budget is B, the maximum allowed string length.
- modulus is M >= 2.
- target is R with 0 <= R < M.

For a string s of length l <= B, simulate the automaton from start. Let v_0 = start and v_i = transitions[v_{i-1}][s_i] for i = 1..l. For each i = 0..l, let b_i = 1 << v_i. Define prefix_xor(s) = b_0 XOR b_1 XOR ... XOR b_l. Equivalently, bit j of prefix_xor(s) is set iff state j is visited an odd number of times, including the initial state.

A string is accepted iff v_l is in accepting. Return the number of strings over alphabet with length at most B, including the empty string, that are accepted and satisfy prefix_xor(s) % modulus == target.

Input limits: 1 <= n <= 14, alphabet size at most 2, 0 <= length_budget <= 45, 2 <= modulus <= 4, 0 <= target < modulus. The largest cases must be handled in about a second.

Worked example:
automaton_prefix_xor_count_budgeted(2, 0, [1], [{0: 1, 1: 0}, {0: 0, 1: 1}], [0, 1], 2, 2, 1) == 2
'''

ENTRY = "automaton_prefix_xor_count_budgeted"


def brute(n, start, accepting, transitions, alphabet, length_budget, modulus, target):
    acc = set(accepting)
    total = 0
    for length in range(length_budget + 1):
        for tup in itertools.product(alphabet, repeat=length):
            v = start
            xor = 1 << v
            for sym in tup:
                v = transitions[v][sym]
                xor ^= 1 << v
            if v in acc and (xor % modulus) == target:
                total += 1
    return total


def _rand_small_case(rng):
    n = rng.randint(1, 4)
    start = rng.randint(0, n - 1)
    accepting = [s for s in range(n) if rng.random() < 0.4]
    if not accepting:
        accepting = [rng.randint(0, n - 1)]
    alphabet = list(range(rng.randint(1, 3)))
    transitions = [{sym: rng.randint(0, n - 1) for sym in alphabet} for _ in range(n)]
    length_budget = rng.randint(0, 3)
    modulus = rng.randint(2, 4)
    target = rng.randint(0, modulus - 1)
    return (n, start, accepting, transitions, alphabet, length_budget, modulus, target)


def gen_small(rng):
    cases = [
        (1, 0, [0], [{0: 0}], [0], 0, 2, 1),
        (1, 0, [0], [{0: 0}], [0], 0, 2, 0),
        (2, 0, [1], [{0: 1, 1: 0}, {0: 0, 1: 1}], [0, 1], 2, 2, 1),
        (2, 0, [0], [{0: 1, 1: 0}, {0: 0, 1: 1}], [0, 1], 2, 2, 0),
        (3, 2, [2], [{0: 0, 1: 1}, {0: 2, 1: 0}, {0: 2, 1: 2}], [0, 1], 1, 2, 0),
        (2, 1, [0, 1], [{0: 0}, {0: 1}], [0], 2, 5, 4),
        (2, 0, [0], [{}, {}], [], 0, 2, 1),
        (2, 0, [1], [{}, {}], [], 0, 2, 1),
    ]
    cases.extend(_rand_small_case(rng) for _ in range(30))
    return cases


def gen_large(rng):
    cases = []
    for idx in range(3):
        n = 14
        start = 0
        if idx == 0:
            accepting = [0, 13]
        elif idx == 1:
            accepting = [13]
        else:
            accepting = [0]
        alphabet = [0, 1]
        transitions = [{sym: rng.randint(0, n - 1) for sym in alphabet} for _ in range(n)]
        length_budget = 45
        modulus = 3
        target = rng.randint(0, modulus - 1)
        cases.append((n, start, accepting, transitions, alphabet, length_budget, modulus, target))
    return cases
