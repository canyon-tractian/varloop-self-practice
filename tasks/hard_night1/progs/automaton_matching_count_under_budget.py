import random
import itertools

SPEC = '''
automaton_matching_count_under_budget(n_states, start, accept_states, transitions, operation_costs, length, budget)

Count the number of distinct digit strings of exactly `length` digits over the alphabet {0,1,2,3,4,5,6,7,8,9} that, when read left to right, take the deterministic automaton from `start` to a state in `accept_states`, while the sum of digit-operation costs over all steps is at most `budget`.

Input rules:
- `n_states` is the number of automaton states, 1 <= n_states <= 80.
- `start` is a valid state index.
- `accept_states` is a list of valid state indices; a path is accepted iff its final state is in this list.
- `transitions` has length `n_states`; `transitions[s]` has length 10; `transitions[s][d]` is the next state after digit `d` is read while in state `s`.
- `operation_costs` has length `n_states`; `operation_costs[s]` has length 10; `operation_costs[s][d]` is the nonnegative integer cost of applying digit `d` while in state `s`.
- `length` is 0 <= length <= 180.
- `budget` is 0 <= budget <= 150.
- Every `operation_costs[s][d]` is between 0 and 4 inclusive.
- Return one integer: the number of accepted digit strings.

Worked example:
automaton_matching_count_under_budget(
    2, 0, [1],
    [[1, 0, 0, 0, 0, 0, 0, 0, 0, 0], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]],
    [[1, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]],
    2, 1
)
returns 19.
'''

ENTRY = "automaton_matching_count_under_budget"


def brute(n_states, start, accept_states, transitions, operation_costs, length, budget):
    accept = set(accept_states)
    total = 0
    for digits in itertools.product(range(10), repeat=length):
        state = start
        cost = 0
        ok = True
        for d in digits:
            cost += operation_costs[state][d]
            if cost > budget:
                ok = False
                break
            state = transitions[state][d]
        if ok and cost <= budget and state in accept:
            total += 1
    return total


def gen_small(rng):
    cases = [
        (1, 0, [0], [[0] * 10], [[0] * 10], 0, 0),
        (1, 0, [], [[0] * 10], [[0] * 10], 0, 0),
        (1, 0, [0], [[0] * 10], [[0] * 10], 1, 0),
        (2, 0, [1], [[1] + [0] * 9, [1] * 10], [[1] + [0] * 9, [0] * 10], 1, 1),
        (2, 0, [1], [[1] + [0] * 9, [1] * 10], [[1] + [0] * 9, [0] * 10], 2, 1),
        (2, 0, [1], [[1] + [0] * 9, [1] * 10], [[2] + [0] * 9, [0] * 10], 1, 1),
        (3, 0, [2], [[0, 0, 0, 0, 0, 1, 0, 0, 0, 0], [1, 1, 1, 1, 1, 1, 1, 2, 1, 1], [2] * 10], [[0] * 10, [0] * 10, [0] * 10], 2, 0),
        (2, 0, [0, 1], [[0] * 10, [1] * 10], [[0] * 10, [0] * 10], 3, 0),
        (2, 0, [1], [[0] * 10, [1] * 10], [[0] * 10, [0] * 10], 2, 0),
        (2, 0, [0], [[0] * 10, [1] * 10], [[0] * 10, [0] * 10], 2, 0),
        (2, 1, [0], [[1] * 10, [0] * 10], [[0] * 10, [0] * 10], 1, 0),
        (2, 0, [1], [[1] * 10, [1] * 10], [[0] * 10, [0] * 10], 2, 0),
        (2, 0, [1], [[1] * 10, [1] * 10], [[1] * 10, [0] * 10], 1, 0),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 3)
        start = rng.randrange(n)
        accept = [i for i in range(n) if rng.random() < 0.4]
        transitions = [[rng.randrange(n) for _ in range(10)] for _ in range(n)]
        costs = [[rng.randint(0, 2) for _ in range(10)] for _ in range(n)]
        length = rng.randint(0, 3)
        budget = rng.randint(0, 4)
        cases.append((n, start, accept, transitions, costs, length, budget))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 80
        start = 0
        accept = [i for i in range(n) if rng.random() < 0.25]
        if not accept:
            accept = [rng.randrange(n)]
        transitions = [[rng.randrange(n) for _ in range(10)] for _ in range(n)]
        costs = [[rng.randint(0, 4) for _ in range(10)] for _ in range(n)]
        cases.append((n, start, accept, transitions, costs, 180, 150))
    return cases
