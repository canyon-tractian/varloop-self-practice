import itertools

SPEC = '''
budget_constrained_automaton_count_strings(alphabet_size, states, transitions, initial_state, accepting_states, length, bound, digit_budget)

Count strings w of length `length` over the alphabet {0, ..., alphabet_size - 1} that satisfy all of the following:

1. Lexicographic validity: w is lexicographically <= `bound`, comparing digit by digit from left to right. `bound` is a string of the same length over the same alphabet.
2. Automaton acceptance: starting from `initial_state`, reading w left to right and applying `transitions[(state, digit)]` ends in a state in `accepting_states`.
3. Digit budget: digit_budget(w), the number of positions whose digit is nonzero, is at most `digit_budget`.

Return the number of such strings.

Input limits: alphabet_size is 2..4, states is 1..6, length is 0..100000, digit_budget is 0..40, and bound has length `length`. The largest inputs must be handled in about a second.

Worked example: alphabet_size=2, states=2,
transitions={(0,0):0, (0,1):1, (1,0):1, (1,1):1},
initial_state=0, accepting_states=[1], length=3, bound="101", digit_budget=1.
The accepted strings lexicographically <= "101" with at most one nonzero digit are "001", "010", and "100", so the return value is 3.
'''

ENTRY = "budget_constrained_automaton_count_strings"

def brute(alphabet_size, states, transitions, initial_state, accepting_states, length, bound, digit_budget):
    count = 0
    for tup in itertools.product(range(alphabet_size), repeat=length):
        w = ''.join(str(d) for d in tup)
        if w > bound:
            continue
        if sum(1 for d in tup if d != 0) > digit_budget:
            continue
        state = initial_state
        for d in tup:
            state = transitions[(state, d)]
        if state in accepting_states:
            count += 1
    return count

def gen_small(rng):
    tuples = [
        (2, 1, {(0, 0): 0, (0, 1): 0}, 0, [0], 0, "", 0),
        (2, 1, {(0, 0): 0, (0, 1): 0}, 0, [0], 1, "0", 0),
        (2, 2, {(0, 0): 0, (0, 1): 1, (1, 0): 1, (1, 1): 1}, 0, [1], 3, "101", 1),
        (2, 2, {(0, 0): 0, (0, 1): 1, (1, 0): 1, (1, 1): 1}, 0, [1], 3, "101", 0),
        (3, 2, {(0, 0): 0, (0, 1): 1, (0, 2): 1, (1, 0): 1, (1, 1): 1, (1, 2): 1}, 0, [1], 2, "21", 1),
    ]
    while len(tuples) < 30:
        q = rng.choice([2, 3])
        s = rng.choice([1, 2, 3])
        n = rng.choice([0, 1, 2, 3, 4])
        b = rng.choice([0, 1, 2, 3])
        transitions = {(st, sym): rng.randrange(s) for st in range(s) for sym in range(q)}
        accepting = [st for st in range(s) if rng.random() < 0.5]
        if not accepting:
            accepting = [rng.randrange(s)]
        bound = ''.join(str(rng.randrange(q)) for _ in range(n))
        tuples.append((q, s, transitions, 0, accepting, n, bound, b))
    return tuples

def gen_large(rng):
    out = []
    for _ in range(3):
        q = rng.choice([2, 3, 4])
        s = rng.choice([3, 4, 5, 6])
        n = 100000
        b = rng.choice([20, 30, 40])
        transitions = {(st, sym): rng.randrange(s) for st in range(s) for sym in range(q)}
        accepting = [st for st in range(s) if rng.random() < 0.4]
        if not accepting:
            accepting = [0]
        bound = ''.join(str(rng.randrange(q)) for _ in range(n))
        out.append((q, s, transitions, 0, accepting, n, bound, b))
    return out
