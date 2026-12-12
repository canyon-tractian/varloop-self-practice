SPEC = '''
balanced_automaton_lex_budget_count(n, alphabet_size, num_states, start_state, transitions, forbidden, target, budget)

Count length-n strings over symbols 0..alphabet_size-1 satisfying all of the following:
- transitions is a num_states x alphabet_size matrix; after reading symbol a in state q, the next state is transitions[q][a].
- A transition (q, a) is forbidden if [q, a] appears in forbidden. Any string using a forbidden transition is invalid.
- Let xor(x) be the bitwise xor of the symbol values in x.
- Let x be lexicographically less than target: at the first position where x and target differ, x has the smaller symbol. If all positions are equal, x is not less than target.
- The string must satisfy xor(x) <= budget.

Return the number of valid strings as an integer.

Limits: 0 <= n <= 5000, 2 <= alphabet_size <= 16, 1 <= num_states <= 5, 0 <= start_state < num_states, 0 <= budget <= 15, and target has length n with entries in [0, alphabet_size). The solution must handle the largest sizes in about a second.

Worked example:
balanced_automaton_lex_budget_count(2, 2, 2, 0, [[0, 1], [1, 0]], [], [1, 0], 1)
returns 2, because the valid strings are 00 and 01.
'''

ENTRY = "balanced_automaton_lex_budget_count"

def brute(n, alphabet_size, num_states, start_state, transitions, forbidden, target, budget):
    forbidden_set = set((int(p[0]), int(p[1])) for p in forbidden)
    symbols = list(range(alphabet_size))
    count = 0

    def rec(pos, state, xor_value, status):
        nonlocal count
        if pos == n:
            if status == 'less' and xor_value <= budget:
                count += 1
            return
        for a in symbols:
            if (state, a) in forbidden_set:
                continue
            if status == 'less':
                new_status = 'less'
            elif status == 'greater':
                new_status = 'greater'
            else:
                if a < target[pos]:
                    new_status = 'less'
                elif a == target[pos]:
                    new_status = 'equal'
                else:
                    new_status = 'greater'
            rec(pos + 1, transitions[state][a], xor_value ^ a, new_status)

    rec(0, start_state, 0, 'equal')
    return count

def gen_small(rng):
    cases = [
        (0, 2, 1, 0, [[0]], [], [], 0),
        (1, 2, 1, 0, [[0]], [], [0], 0),
        (1, 2, 1, 0, [[0]], [], [1], 1),
        (1, 2, 1, 0, [[0]], [], [0], 1),
        (2, 2, 2, 0, [[0, 1], [1, 0]], [], [1, 0], 1),
        (2, 2, 1, 0, [[0]], [], [0, 0], 1),
        (2, 2, 1, 0, [[0]], [], [1, 1], 0),
        (2, 2, 1, 0, [[0]], [], [1, 0], 0),
        (2, 3, 2, 1, [[0, 1, 1], [1, 0, 0]], [[1, 2]], [2, 0], 2),
        (3, 2, 2, 0, [[0, 1], [1, 0]], [[0, 1]], [1, 1, 1], 1),
        (3, 4, 3, 2, [[0, 1, 2, 0], [1, 0, 1, 2], [2, 2, 0, 1]], [[0, 3], [2, 0]], [3, 1, 2], 3),
        (2, 4, 2, 0, [[1, 0, 1, 0], [0, 1, 0, 1]], [], [3, 3], 3),
    ]
    while len(cases) < 25:
        n = rng.choice([0, 1, 2, 3])
        alphabet_size = rng.choice([2, 3, 4])
        num_states = rng.choice([1, 2, 3])
        start_state = rng.randint(0, num_states - 1)
        transitions = [[rng.randint(0, num_states - 1) for _ in range(alphabet_size)] for _ in range(num_states)]
        forbidden = []
        for _ in range(rng.randint(0, 2)):
            forbidden.append([rng.randint(0, num_states - 1), rng.randint(0, alphabet_size - 1)])
        target = [rng.randint(0, alphabet_size - 1) for _ in range(n)]
        budget = rng.randint(0, alphabet_size - 1)
        cases.append((n, alphabet_size, num_states, start_state, transitions, forbidden, target, budget))
    return cases

def gen_large(rng):
    budgets = [0, 7, 15]
    cases = []
    for budget in budgets:
        n = 5000
        alphabet_size = 16
        num_states = 5
        start_state = rng.randint(0, num_states - 1)
        transitions = [[rng.randint(0, num_states - 1) for _ in range(alphabet_size)] for _ in range(num_states)]
        forbidden = []
        for _ in range(20):
            forbidden.append([rng.randint(0, num_states - 1), rng.randint(0, alphabet_size - 1)])
        target = [rng.randint(0, alphabet_size - 1) for _ in range(n)]
        cases.append((n, alphabet_size, num_states, start_state, transitions, forbidden, target, budget))
    return cases
