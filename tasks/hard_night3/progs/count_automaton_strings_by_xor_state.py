SPEC = '''
count_automaton_strings_by_xor_state(alphabet, start, accept, delta, weight, n, mod)

Given a deterministic finite automaton over a list of alphabet symbols, a start state, a list of accepting states, a complete transition function delta, and a complete xor weight function weight, count the accepted strings of length n modulo a prime, grouped by xor rank.

Arguments:
- alphabet: list of 1 to 3 distinct string symbols.
- start: integer state id.
- accept: list of integer state ids.
- delta: dict mapping (state, symbol) -> next state. It contains every (state, symbol) pair.
- weight: dict mapping (state, symbol) -> integer xor weight. It contains every (state, symbol) pair.
- n: nonnegative integer length of strings to count.
- mod: prime modulus.

For a string s = s_0 ... s_{n-1}, simulate from start, maintaining the xor of the weights of the traversed transitions. The xor rank is that xor integer. If the final state is in accept, increment the count for that xor rank modulo mod.

Return:
- a dict mapping xor rank (integer) -> number of accepted strings with that rank modulo mod.
- If no accepted string exists, return {}.

Rules:
- All strings of length n over alphabet are considered.
- Counts are reduced modulo mod.
- xor is bitwise xor of nonnegative integers.
- n may be 0; then the empty string is considered and its xor rank is 0.

Input limits:
- alphabet size at most 3.
- number of states at most 80.
- n at most 20000.
- weights at most 15.
- mod is a prime at most 99991.
- A solution must handle the largest inputs in about one second.

Worked example:
count_automaton_strings_by_xor_state(
    ['a', 'b'], 0, [1],
    {(0, 'a'): 1, (0, 'b'): 0, (1, 'a'): 0, (1, 'b'): 1},
    {(0, 'a'): 1, (0, 'b'): 0, (1, 'a'): 2, (1, 'b'): 0},
    2, 5
)
returns {1: 2}.
'''

ENTRY = "count_automaton_strings_by_xor_state"

def brute(alphabet, start, accept, delta, weight, n, mod):
    counts = {}
    for s in itertools.product(alphabet, repeat=n):
        state = start
        rank = 0
        for symbol in s:
            rank ^= weight[(state, symbol)]
            state = delta[(state, symbol)]
        if state in accept:
            counts[rank] = (counts.get(rank, 0) + 1) % mod
    return counts

def gen_small(rng):
    tuples = [
        (['a'], 0, [0], {(0, 'a'): 0}, {(0, 'a'): 0}, 0, 2),
        (['a'], 0, [0], {(0, 'a'): 0}, {(0, 'a'): 5}, 1, 3),
        (['a', 'b'], 0, [], {(0, 'a'): 0, (0, 'b'): 0}, {(0, 'a'): 1, (0, 'b'): 1}, 2, 5),
        (['a', 'b'], 0, [0], {(0, 'a'): 0, (0, 'b'): 0}, {(0, 'a'): 0, (0, 'b'): 0}, 3, 7),
        (['a', 'b'], 0, [1], {(0, 'a'): 1, (0, 'b'): 0, (1, 'a'): 0, (1, 'b'): 1}, {(0, 'a'): 1, (0, 'b'): 2, (1, 'a'): 3, (1, 'b'): 0}, 2, 5),
        (['a', 'b'], 0, [0, 1], {(0, 'a'): 1, (0, 'b'): 1, (1, 'a'): 0, (1, 'b'): 0}, {(0, 'a'): 1, (0, 'b'): 1, (1, 'a'): 1, (1, 'b'): 1}, 2, 2),
        (['a', 'b', 'c'], 0, [2], {(0, 'a'): 1, (0, 'b'): 2, (0, 'c'): 0, (1, 'a'): 2, (1, 'b'): 0, (1, 'c'): 1, (2, 'a'): 0, (2, 'b'): 1, (2, 'c'): 2}, {(0, 'a'): 0, (0, 'b'): 1, (0, 'c'): 2, (1, 'a'): 3, (1, 'b'): 0, (1, 'c'): 1, (2, 'a'): 2, (2, 'b'): 3, (2, 'c'): 0}, 2, 7),
        (['a'], 1, [1], {(1, 'a'): 1}, {(1, 'a'): 15}, 2, 11),
        (['a', 'b'], 0, [0], {(0, 'a'): 0, (0, 'b'): 0}, {(0, 'a'): 8, (0, 'b'): 8}, 2, 5),
        (['a', 'b'], 0, [0], {(0, 'a'): 0, (0, 'b'): 0}, {(0, 'a'): 1, (0, 'b'): 2}, 1, 3),
        (['a', 'b'], 0, [1], {(0, 'a'): 1, (0, 'b'): 1, (1, 'a'): 0, (1, 'b'): 0}, {(0, 'a'): 3, (0, 'b'): 3, (1, 'a'): 0, (1, 'b'): 0}, 2, 5),
        (['a', 'b', 'c'], 0, [0], {(0, 'a'): 0, (0, 'b'): 0, (0, 'c'): 0}, {(0, 'a'): 0, (0, 'b'): 0, (0, 'c'): 0}, 4, 2),
    ]
    primes = [2, 3, 5, 7, 11]
    while len(tuples) < 30:
        alphabet = ['a', 'b'] if rng.random() < 0.7 else ['a', 'b', 'c']
        states = list(range(rng.randint(1, 3)))
        delta = {(s, sym): rng.choice(states) for s in states for sym in alphabet}
        weight = {(s, sym): rng.randint(0, 3) for s in states for sym in alphabet}
        accept = [s for s in states if rng.random() < 0.4]
        n = rng.randint(0, 4)
        mod = rng.choice(primes)
        tuples.append((alphabet, rng.choice(states), accept, delta, weight, n, mod))
    return tuples

def gen_large(rng):
    alphabet = ['a', 'b', 'c']
    states = list(range(80))
    result = []
    for _ in range(3):
        delta = {(s, sym): rng.randrange(80) for s in states for sym in alphabet}
        weight = {(s, sym): rng.randint(0, 15) for s in states for sym in alphabet}
        accept = [s for s in states if rng.random() < 0.25]
        if not accept:
            accept = [0]
        result.append((alphabet, 0, accept, delta, weight, 20000, 99991))
    return result
