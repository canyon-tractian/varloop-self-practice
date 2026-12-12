SPEC = '''
mod_prime_horner_automata_count_even_runs(n_states, start, accepting, transitions, length, modulus)

Count binary strings of length `length` that are accepted by a deterministic finite automaton, have an even number of runs, and whose Horner evaluation modulo `modulus` is zero.

Arguments:
- `n_states`: integer number of DFA states, 1 <= n_states <= 80.
- `start`: integer state index, 0 <= start < n_states.
- `accepting`: list of distinct state indices that are accepting.
- `transitions`: list of length `n_states`; `transitions[s]` is `[next_state_for_bit_0, next_state_for_bit_1]`.
- `length`: integer number of bits to generate, 0 <= length <= 80.
- `modulus`: prime integer, 2 <= modulus <= 1000.

Rules:
- A binary string is read left to right. The DFA starts in `start` and moves using `transitions`.
- The Horner value of a bit string `b_1...b_length` is computed as `v = 0`, then for each bit `b`: `v = (2*v + b) mod modulus`. The empty string has Horner value `0`.
- A run is a maximal block of identical adjacent bits. The empty string has `0` runs; a one-bit string has `1` run. The string must have an even number of runs.
- The string is counted only if the DFA ends in a state in `accepting`, the number of runs is even, and the Horner value modulo `modulus` is `0`.
- Return the count modulo `1000000007`.

Limits:
- `n_states` up to 80, `length` up to 80, `modulus` up to 997.
- A correct solution must handle `n_states=80`, `length=80`, `modulus=997` in about one second.

Worked example:
`mod_prime_horner_automata_count_even_runs(1, 0, [0], [[0, 0]], 2, 2)` returns `1`, because only the string `"10"` is accepted, has two runs, and has Horner value `2`, which is `0 mod 2`.
'''

ENTRY = "mod_prime_horner_automata_count_even_runs"

def brute(n_states, start, accepting, transitions, length, modulus):
    MOD = 1_000_000_007
    acc = set(accepting)
    count = 0
    for mask in range(1 << length):
        state = start
        value = 0
        runs = 0
        prev = None
        for i in range(length):
            bit = (mask >> (length - 1 - i)) & 1
            state = transitions[state][bit]
            value = (value * 2 + bit) % modulus
            if prev is None:
                runs = 1
            elif bit != prev:
                runs += 1
            prev = bit
        if state in acc and runs % 2 == 0 and value % modulus == 0:
            count += 1
    return count % MOD

def gen_small(rng):
    return [
        (1, 0, [0], [[0, 0]], 0, 2),
        (1, 0, [], [[0, 0]], 0, 3),
        (1, 0, [0], [[0, 0]], 1, 2),
        (1, 0, [0], [[0, 0]], 1, 3),
        (1, 0, [0], [[0, 0]], 2, 2),
        (1, 0, [0], [[0, 0]], 2, 3),
        (1, 0, [0], [[0, 0]], 3, 2),
        (1, 0, [0], [[0, 0]], 4, 3),
        (2, 0, [1], [[0, 1], [1, 1]], 2, 3),
        (2, 0, [1], [[0, 1], [1, 1]], 2, 2),
        (2, 0, [1], [[0, 1], [1, 1]], 3, 2),
        (2, 0, [0, 1], [[0, 1], [1, 0]], 2, 3),
        (2, 1, [0], [[1, 0], [0, 1]], 3, 2),
        (3, 0, [2], [[0, 1], [1, 2], [2, 2]], 3, 2),
        (3, 0, [2], [[0, 1], [1, 2], [2, 2]], 4, 3),
        (3, 1, [0, 2], [[1, 2], [0, 1], [2, 0]], 4, 5),
        (2, 0, [1], [[1, 0], [0, 1]], 4, 2),
        (2, 0, [0], [[0, 1], [1, 0]], 4, 3),
        (4, 0, [3], [[0, 1], [1, 2], [2, 3], [3, 3]], 4, 2),
        (4, 0, [3], [[0, 1], [1, 2], [2, 3], [3, 3]], 5, 2),
        (2, 1, [0, 1], [[1, 0], [1, 0]], 5, 2),
        (2, 0, [1], [[1, 1], [0, 1]], 5, 3),
        (3, 2, [0], [[1, 2], [2, 0], [0, 1]], 5, 2),
        (2, 0, [0, 1], [[0, 1], [1, 0]], 6, 2),
        (3, 0, [1], [[0, 1], [1, 2], [2, 1]], 6, 3),
        (2, 0, [1], [[1, 0], [1, 1]], 6, 5),
        (3, 0, [2], [[0, 1], [1, 1], [2, 0]], 6, 2),
        (2, 0, [0], [[0, 1], [0, 1]], 7, 2),
        (3, 1, [2], [[1, 2], [2, 0], [1, 1]], 7, 3),
        (4, 0, [1, 3], [[0, 1], [1, 2], [2, 3], [3, 0]], 7, 2),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 80
        transitions = [[rng.randrange(n), rng.randrange(n)] for _ in range(n)]
        accepting = [i for i in range(n) if rng.random() < 0.25]
        start = rng.randrange(n)
        cases.append((n, start, accepting, transitions, 80, 997))
    return cases
