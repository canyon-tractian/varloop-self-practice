SPEC = '''
digit_automaton_energy_bounded_count(base, transitions, start, accept, digit_cost, n, energy_limit)

Count the number of strings of length exactly n over the base-b digit alphabet {0, 1, ..., base-1} that are accepted by a deterministic finite automaton and whose total digit cost is at most energy_limit.

Arguments:
- base: int, 2 <= base <= 4.
- transitions: list of lists, length m (1 <= m <= 5). transitions[s][d] is the next state after reading digit d in state s. All values are ints in [0, m-1].
- start: int in [0, m-1].
- accept: list of ints, a subset of [0, m-1].
- digit_cost: list of length base, nonnegative ints <= 3. digit_cost[d] is the energy cost of digit d.
- n: int, 0 <= n <= 10^9.
- energy_limit: int, 0 <= energy_limit <= 300.

Return value:
- int: exact number of length-n strings accepted by the automaton with sum(digit_cost[d] for d in string) <= energy_limit.

Rules:
- The empty string is counted when n = 0 and start is in accept and energy_limit >= 0.
- Costs are additive over the digits of the string.
- The automaton is deterministic; each digit has exactly one transition.
- The solution must handle the largest allowed inputs in about one second.

Worked example:
digit_automaton_energy_bounded_count(2, [[0, 1], [0, 1]], 0, [1], [0, 1], 2, 1)
returns 1.
The only accepted length-2 string with cost at most 1 is "01": it costs 1 and ends in state 1.
'''

ENTRY = "digit_automaton_energy_bounded_count"

def brute(base, transitions, start, accept, digit_cost, n, energy_limit):
    accept_set = set(accept)
    count = 0
    for s in itertools.product(range(base), repeat=n):
        state = start
        cost = 0
        for d in s:
            state = transitions[state][d]
            cost += digit_cost[d]
            if cost > energy_limit:
                break
        if cost <= energy_limit and state in accept_set:
            count += 1
    return count

def gen_small(rng):
    tuples = [
        (2, [[0, 0], [0, 0]], 0, [0], [0, 1], 0, 0),
        (2, [[0, 1], [1, 0]], 0, [1], [0, 1], 0, 0),
        (2, [[0, 1], [0, 1]], 0, [1], [0, 1], 1, 0),
        (2, [[0, 1], [0, 1]], 0, [1], [0, 1], 1, 1),
        (2, [[0, 1], [0, 1]], 0, [1], [0, 1], 2, 1),
        (2, [[0, 1], [0, 1]], 0, [1], [0, 1], 2, 2),
        (3, [[0, 1, 2], [2, 0, 1], [1, 2, 0]], 0, [2], [0, 1, 2], 2, 3),
        (2, [[1, 1], [0, 0]], 1, [0], [1, 1], 3, 2),
        (2, [[0, 0], [1, 1]], 0, [0, 1], [0, 0], 3, 0),
        (3, [[0, 0, 0], [1, 1, 1], [2, 2, 2]], 2, [2], [2, 1, 0], 2, 2),
    ]
    for _ in range(35):
        b = rng.choice([2, 3])
        m = rng.randint(2, 3)
        transitions = [[rng.randrange(m) for _ in range(b)] for _ in range(m)]
        start = rng.randrange(m)
        accept = [s for s in range(m) if rng.random() < 0.45]
        digit_cost = [rng.randint(0, 2) for _ in range(b)]
        n = rng.randint(0, 3)
        energy_limit = rng.randint(0, 4)
        tuples.append((b, transitions, start, accept, digit_cost, n, energy_limit))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        b = 4
        m = 5
        n = 10 ** 9
        energy_limit = 300
        transitions = [[rng.randrange(m) for _ in range(b)] for _ in range(m)]
        start = rng.randrange(m)
        accept = [s for s in range(m) if rng.random() < 0.5]
        if not accept:
            accept = [0]
        digit_cost = [rng.randint(0, 3) for _ in range(b)]
        tuples.append((b, transitions, start, accept, digit_cost, n, energy_limit))
    return tuples
