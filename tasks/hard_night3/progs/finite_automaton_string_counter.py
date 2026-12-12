SPEC = '''finite_automaton_string_counter(n, alphabet, transitions, start, accepting, mod)

Count the number of length-n strings over `alphabet` that are accepted by a deterministic finite automaton, modulo `mod`.

Arguments:
- `n`: nonnegative integer length of strings to count.
- `alphabet`: list of distinct symbols, each a plain literal.
- `transitions`: dict mapping `(state, symbol)` to next state. It must be complete for every state in the automaton and every symbol in `alphabet`.
- `start`: initial state.
- `accepting`: list of accepting states.
- `mod`: positive integer modulus.

Return value:
- A single integer in `[0, mod - 1]`, equal to the number of length-`n` strings accepted by the automaton modulo `mod`.

Rules:
- The automaton is deterministic and total on the given alphabet.
- States are nonnegative integers.
- `n = 0` counts the empty string: return `1 % mod` if `start` is accepting, otherwise `0`.
- Strings are processed left to right.
- The solution must handle the largest allowed sizes in about a second.

Input limits:
- `n` up to `10**18`.
- At most `60` states.
- At most `8` symbols in the alphabet.
- `mod` up to `10**9 + 7`.

Worked example:
`finite_automaton_string_counter(2, [0, 1], {(0, 0): 1, (0, 1): 0, (1, 0): 0, (1, 1): 1}, 0, [1], 10)`
returns `2`.
The accepted length-2 strings are `01` and `10`.
'''

ENTRY = "finite_automaton_string_counter"

def brute(n, alphabet, transitions, start, accepting, mod):
    acc = set(accepting)
    if n == 0:
        return (1 if start in acc else 0) % mod

    count = 0

    def rec(pos, state):
        nonlocal count
        if pos == n:
            if state in acc:
                count += 1
            return
        for sym in alphabet:
            rec(pos + 1, transitions[(state, sym)])

    rec(0, start)
    return count % mod

def gen_small(rng):
    fixed = [
        (0, [0], {(0, 0): 0}, 0, [0], 5),
        (0, [0], {(0, 0): 0}, 0, [], 5),
        (1, [0], {(0, 0): 0}, 0, [0], 5),
        (4, [0], {(0, 0): 0}, 0, [0], 5),
        (2, [0, 1], {(0, 0): 1, (0, 1): 0, (1, 0): 0, (1, 1): 1}, 0, [1], 10),
        (2, [0, 1], {(0, 0): 0, (0, 1): 0, (1, 0): 1, (1, 1): 1}, 0, [0], 3),
        (3, [0, 1], {(0, 0): 0, (0, 1): 1, (1, 0): 1, (1, 1): 0}, 0, [0], 7),
        (2, [0], {(0, 0): 0, (1, 0): 1}, 0, [0, 1], 2),
        (2, [0, 1], {(0, 0): 0, (0, 1): 0, (1, 0): 1, (1, 1): 1}, 1, [1], 1),
        (5, [0], {(0, 0): 0}, 0, [0], 100),
        (3, [0, 1, 2], {(0, 0): 0, (0, 1): 1, (0, 2): 2, (1, 0): 1, (1, 1): 2, (1, 2): 0, (2, 0): 2, (2, 1): 0, (2, 2): 1}, 0, [2], 11),
        (2, [0, 1], {(0, 0): 0, (0, 1): 0, (1, 0): 1, (1, 1): 1}, 0, [], 4),
    ]

    def random_case():
        states = list(range(rng.randint(1, 4)))
        alpha = list(range(rng.randint(1, 3)))
        trans = {(s, a): rng.choice(states) for s in states for a in alpha}
        acc = [s for s in states if rng.random() < 0.4]
        start = rng.choice(states)
        n = rng.randint(0, 3)
        mod = rng.choice([2, 3, 5, 7, 10, 100])
        return (n, alpha, trans, start, acc, mod)

    cases = list(fixed)
    while len(cases) < 35:
        cases.append(random_case())
    return cases

def gen_large(rng):
    mod = 10**9 + 7
    cases = []
    for _ in range(3):
        states = list(range(60))
        alpha = list(range(8))
        trans = {(s, a): rng.randrange(60) for s in states for a in alpha}
        acc = [s for s in states if rng.random() < 0.35]
        start = rng.randrange(60)
        cases.append((10**18, alpha, trans, start, acc, mod))
    return cases
