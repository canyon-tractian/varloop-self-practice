```python
import itertools

SPEC = '''carry_lookahead_automaton_count_paths(num_states, start, accepting, transitions, length, carry_bound)

A deterministic finite automaton over decimal digits has states 0..num_states-1. The start state is `start`; accepting states are listed in `accepting`. A carry register starts at 0. On reading digit d in 0..9 from state s with current carry c, the transition is `transitions[s][d] = (next_state, carry_increment)`. The next carry is `c + d + carry_increment`; if it exceeds `carry_bound`, the path is invalid. Otherwise the automaton moves to `next_state` with that next carry. After `length` digits, the path is accepted iff the current state is in `accepting`. Return the number of valid digit strings of length `length` that are accepted, modulo 1000000007.

Input limits: 1 <= num_states <= 20, 0 <= start < num_states, accepting is a list of distinct state indices, 0 <= carry_bound <= 4, 0 <= length <= 10**18, carry_increment is 0, 1, or 2, and next_state is a valid state. The largest cases must be handled in about a second.

Worked example: carry_lookahead_automaton_count_paths(2, 0, [1], [[(0,0),(1,0),(0,2),(0,2),(0,2),(0,2),(0,2),(0,2),(0,2),(0,2)], [(1,0),(0,0),(1,2),(1,2),(1,2),(1,2),(1,2),(1,2),(1,2),(1,2)]], 2, 1) returns 2.'''

ENTRY = "carry_lookahead_automaton_count_paths"

def brute(num_states, start, accepting, transitions, length, carry_bound):
    MOD = 1_000_000_007
    count = 0
    for digits in itertools.product(range(10), repeat=length):
        s = start
        c = 0
        ok = True
        for d in digits:
            ns, inc = transitions[s][d]
            c2 = c + d + inc
            if c2 > carry_bound:
                ok = False
                break
            s = ns
            c = c2
        if ok and s in accepting:
            count = (count + 1) % MOD
    return count

def gen_small(rng):
    cases = []
    cases.append((1, 0, [0], [[(0, 0) for _ in range(10)]], 0, 0))
    cases.append((1, 0, [], [[(0, 0) for _ in range(10)]], 0, 3))
    cases.append((1, 0, [0], [[(0, 0) if d == 0 else (0, 1) for d in range(10)]], 1, 0))
    cases.append((1, 0, [0], [[(0, 0) for _ in range(10)]], 2, 0))
    cases.append((2, 0, [1], [
        [(0, 0), (1, 0), (0, 2), (0, 2), (0, 2), (0, 2), (0, 2), (0, 2), (0, 2), (0, 2)],
        [(1, 0), (0, 0), (1, 2), (1, 2), (1, 2), (1, 2), (1, 2), (1, 2), (1, 2), (1, 2)],
    ], 2, 1))
    cases.append((2, 1, [0], [
        [(0, 0) for _ in range(10)],
        [(0, 0) if d == 0 else (1, 0) for d in range(10)],
    ], 1, 0))
    cases.append((3, 2, [0, 2], [
        [(1, 0) for _ in range(10)],
        [(2, 1) for _ in range(10)],
        [(0, 2) for _ in range(10)],
    ], 2, 4))
    cases.append((2, 0, [0, 1], [
        [(0, 0) for _ in range(10)],
        [(1, 0) for _ in range(10)],
    ], 3, 4))
    cases.append((2, 0, [1], [
        [(1, 0) if d == 9 else (0, 0) for d in range(10)],
        [(0, 0) for _ in range(10)],
    ], 1, 9))
    cases.append((1, 0, [0], [[(0, 2) for _ in range(10)]], 1, 1))
    for _ in range(18):
        n = rng.randint(1, 3)
        b = rng.randint(0, 2)
        length = rng.randint(0, 3)
        transitions = [[(rng.randint(0, n - 1), rng.randint(0, 2)) for _ in range(10)] for _ in range(n)]
        start = rng.randint(0, n - 1)
        accepting = [i for i in range(n) if rng.random() < 0.5]
        cases.append((n, start, accepting, transitions, length, b))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20
        b = 4
        length = 10 ** 18
        transitions = [[(rng.randint(0, n - 1), rng.randint(0, 2)) for _