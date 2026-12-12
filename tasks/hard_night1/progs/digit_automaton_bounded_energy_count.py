import itertools

SPEC = '''
digit_automaton_bounded_energy_count(base, length, transitions, initial, accepting, digit_energy, budget)

Count strings of length exactly `length` over digits `0 .. base - 1` that are accepted by a deterministic finite automaton and whose total digit energy is at most `budget`. Return the count modulo 1000000007.

Rules:
- `base` is an integer from 2 to 4.
- `length` is an integer from 0 to 10**18.
- `transitions` is a list of `m` lists, where `1 <= m <= 4`; `transitions[s][d]` is the next state after reading digit `d` in state `s`, and every entry is an integer from 0 to `m - 1`.
- `initial` is an integer from 0 to `m - 1`.
- `accepting` is a list of state indices from 0 to `m - 1`; it may be empty.
- `digit_energy` is a list of length `base`, with each entry an integer from 0 to 3.
- `budget` is an integer from 0 to 8.
- The energy of a string is the sum of `digit_energy[d]` over its digits.
- A string is accepted iff, starting from `initial`, reading its digits in order ends in a state listed in `accepting`.
- For `length == 0`, the empty string is considered: it has energy 0 and is accepted iff `initial` is in `accepting`.
- The solution must handle the largest allowed sizes, including `length == 10**18`, in about one second.

Worked example:
digit_automaton_bounded_energy_count(2, 2, [[0, 1], [1, 0]], 0, [1], [0, 1], 1)
returns 2.
'''

ENTRY = "digit_automaton_bounded_energy_count"

def brute(base, length, transitions, initial, accepting, digit_energy, budget):
    MOD = 10 ** 9 + 7
    count = 0
    for tup in itertools.product(range(base), repeat=length):
        state = initial
        energy = 0
        ok = True
        for d in tup:
            energy += digit_energy[d]
            if energy > budget:
                ok = False
                break
            state = transitions[state][d]
        if ok and state in accepting:
            count = (count + 1) % MOD
    return count

def gen_small(rng):
    cases = [
        (2, 0, [[0, 0]], 0, [0], [0, 0], 0),
        (2, 0, [[0, 0]], 0, [], [0, 0], 0),
        (2, 1, [[0, 1], [1, 0]], 0, [1], [0, 1], 0),
        (2, 1, [[0, 1], [1, 0]], 0, [1], [0, 1], 1),
        (2, 2, [[0, 1], [1, 0]], 0, [1], [0, 1], 1),
        (2, 2, [[0, 1], [1, 0]], 0, [0], [0, 1], 1),
        (3, 2, [[0, 1, 2], [1, 2, 0], [2, 0, 1]], 0, [2], [1, 1, 1], 2),
        (2, 3, [[0, 1], [1, 0]], 0, [1], [0, 0], 0),
        (2, 1, [[0, 0], [1, 1]], 1, [1], [3, 3], 8),
        (4, 0, [[0, 0, 0, 0]], 0, [0], [3, 3, 3, 3], 8),
        (2, 2, [[0, 0], [0, 0]], 0, [0], [3, 3], 5),
        (2, 2, [[0, 0], [0, 0]], 0, [0], [3, 3], 6),
        (2, 2, [[0, 1], [1, 0]], 1, [0], [1, 1], 2),
        (3, 1, [[2, 0, 1], [1, 2, 0]], 0, [2], [2, 0, 1], 2),
    ]
    while len(cases) < 30:
        b = rng.randint(2, 3)
        m = rng.randint(1, 3)
        n = rng.randint(0, 3)
        transitions = [[rng.randrange(m) for _ in range(b)] for _ in range(m)]
        initial = rng.randrange(m)
        accepting = [s for s in range(m) if rng.random() < 0.5]
        digit_energy = [rng.randint(0, 2) for _ in range(b)]
        budget = rng.randint(0, 3)
        cases.append((b, n, transitions, initial, accepting, digit_energy, budget))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        b = 4
        m = 4
        n = 10 ** 18
        transitions = [[rng.randrange(m) for _ in range(b)] for _ in range(m)]
        initial = rng.randrange(m)
        accepting = [s for s in range(m) if rng.random() < 0.5]
        if not accepting:
            accepting = [initial]
        digit_energy = [rng.randint(0, 3) for _ in range(b)]
        budget = 8
        cases.append((b, n, transitions, initial, accepting, digit_energy, budget))
    return cases
