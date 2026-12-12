import itertools

SPEC = '''
automaton_budget_state_count_mod_prime(num_states, start, accepting, alphabet, transitions, n, budget, p)

You are given a deterministic finite automaton and asked to count accepted strings of length n whose total transition cost is at most budget, modulo p.

Arguments:
- num_states: integer m, the number of states, 1 <= m <= 80. States are numbered 0 through m - 1.
- start: integer state index, 0 <= start < m.
- accepting: list of state indices that are accepting.
- alphabet: list of 1 to 4 distinct symbols.
- transitions: list of tuples (from_state, symbol, to_state, cost). For every state s and every symbol a in alphabet, there is exactly one tuple (s, a, t, c). cost c is a nonnegative integer, 0 <= c <= 3.
- n: nonnegative integer length of strings to count, 0 <= n <= 600.
- budget: nonnegative integer maximum total cost, 0 <= budget <= 250.
- p: prime number, 2 <= p <= 999983.

Return value:
- The number of strings of length n over alphabet that lead from start to an accepting state and whose sum of transition costs is at most budget, modulo p. Return a nonnegative integer.

Rules:
- A string is accepted iff following the unique transition for each symbol from start ends in a state listed in accepting.
- The cost of a string is the sum of the costs of the transitions used.
- The count is taken modulo p.
- The solution must handle the largest allowed sizes in about a second.

Worked example:
automaton_budget_state_count_mod_prime(2, 0, [1], ["a", "b"], [(0, "a", 1, 1), (0, "b", 0, 2), (1, "a", 0, 1), (1, "b", 1, 1)], 2, 2, 7)
returns 1.
'''

ENTRY = "automaton_budget_state_count_mod_prime"

def brute(num_states, start, accepting, alphabet, transitions, n, budget, p):
    trans = {}
    for from_state, symbol, to_state, cost in transitions:
        trans[(from_state, symbol)] = (to_state, cost)

    count = 0
    for word in itertools.product(alphabet, repeat=n):
        state = start
        cost = 0
        ok = True
        for symbol in word:
            to_state, step_cost = trans[(state, symbol)]
            cost += step_cost
            if cost > budget:
                ok = False
                break
            state = to_state
        if ok and state in accepting:
            count += 1
    return count % p

def gen_small(rng):
    cases = [
        (1, 0, [0], ["a"], [(0, "a", 0, 0)], 0, 0, 7),
        (1, 0, [], ["a"], [(0, "a", 0, 0)], 0, 0, 7),
        (2, 0, [1], ["a"], [(0, "a", 1, 1), (1, "a", 0, 1)], 3, 10, 7),
        (2, 0, [1], ["a"], [(0, "a", 1, 1), (1, "a", 0, 1)], 3, 2, 7),
        (2, 0, [1], ["a"], [(0, "a", 1, 0), (1, "a", 1, 0)], 4, 0, 7),
        (1, 0, [0], ["a", "b"], [(0, "a", 0, 1), (0, "b", 0, 1)], 4, 10, 2),
        (1, 0, [0], ["a", "b"], [(0, "a", 0, 1), (0, "b", 0, 1)], 3, 10, 2),
        (1, 0, [0], ["a", "b"], [(0, "a", 0, 1), (0, "b", 0, 1)], 3, 10, 3),
        (2, 0, [1], ["a", "b"], [(0, "a", 1, 1), (0, "b", 1, 1), (1, "a", 1, 1), (1, "b", 1, 1)], 2, 1, 5),
        (2, 0, [1], ["a", "b"], [(0, "a", 1, 1), (0, "b", 1, 1), (1, "a", 1, 1), (1, "b", 1, 1)], 2, 2, 5),
        (2, 0, [1], ["a", "b"], [(0, "a", 1, 1), (0, "b", 0, 1), (1, "a", 1, 1), (1, "b", 1, 1)], 2, 2, 7),
        (3, 0, [2], ["a"], [(0, "a", 1, 1), (1, "a", 2, 1), (2, "a", 2, 1)], 2, 10, 7),
        (3, 0, [2], ["a"], [(0, "a", 1, 1), (1, "a", 2, 1), (2, "a", 2, 1)], 1, 10, 7),
        (2, 0, [1], ["a", "b"], [(0, "a", 1, 0), (0, "b", 0, 0), (1, "a", 1, 0), (1, "b", 1, 0)], 5, 0, 7),
        (2, 0, [1], ["a", "b"], [(0, "a", 1, 0), (0, "b", 0, 0), (1, "a", 1, 0), (1, "b", 1, 0)], 5, 0, 2),
        (2, 0, [1], ["a", "b"], [(0, "a", 1, 2), (0, "b", 0, 2), (1, "a", 1, 2), (1, "b", 1, 2)], 2, 4, 7),
        (2, 0, [1], ["a", "b"], [(0, "a", 1, 2), (0, "b", 0, 2), (1, "a", 1, 2), (1, "b", 1, 2)], 2, 3, 7),
        (2, 0, [1], ["a", "b"], [(0, "a", 1, 2), (0, "b", 0, 2), (1, "a", 1, 2), (1, "b", 1, 2)], 2, 5, 7),
    ]

    for _ in range(7):
        m = rng.randint(1, 4)
        k = rng.randint(1, 3)
        alpha = ["a", "b", "c"][:k]
        start = rng.randrange(m)
        accepting = [i for i in range(m) if rng.random() < 0.4]
        transitions = []
        for s in range(m):
            for symbol in alpha:
                transitions.append((s, symbol, rng.randrange(m), rng.randint(0, 2)))
        n = rng.randint(0, 4)
        budget = rng.randint(0, 3)
        p = rng.choice([2, 3, 5, 7, 97])
        cases.append((m, start, accepting, alpha, transitions, n, budget, p))

    return cases

def gen_large(rng):
    cases = []
    for p in (2, 3, 999983):
        m = 80
        alpha = ["a", "b", "c", "d"]
        start = rng.randrange(m)
        accepting = [i for i in range(m) if rng.random() < 0.25]
        transitions = []
        for s in range(m):
            for symbol in alpha:
                transitions.append((s, symbol, rng.randrange(m), rng.randint(0, 3)))
        cases.append((m, start, accepting, alpha, transitions, 600, 250, p))
    return cases
