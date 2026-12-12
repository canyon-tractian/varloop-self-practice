SPEC = '''
bounded_automaton_histogram_string_count(n, m, start, accepts, transitions, min_ones, max_ones)

Count binary strings of length n over {'0', '1'} that are accepted by a deterministic finite automaton and whose number of '1's is within the inclusive histogram-frequency bounds [min_ones, max_ones].

Input:
- n: length of each binary string, 0 <= n <= 2000.
- m: number of automaton states, 1 <= m <= 6.
- start: initial state index, 0 <= start < m.
- accepts: list of accepting state indices.
- transitions: list of length m; transitions[s] = (next_state_on_'0', next_state_on_'1'), each in [0, m).
- min_ones, max_ones: integers with 0 <= min_ones <= max_ones <= n.

Return:
- A Python int: the number of length-n binary strings accepted by the automaton and having between min_ones and max_ones ones inclusive.

Rules:
- The automaton is deterministic and processes symbols left to right.
- A string is accepted iff its final state is in accepts.
- The histogram frequency bound applies only to symbol '1'; the number of '0's is n minus the number of '1's.
- The solution must handle the largest allowed inputs in about one second.

Worked example:
bounded_automaton_histogram_string_count(2, 2, 0, [1], [(1, 0), (0, 1)], 1, 1) == 2
The accepted strings are '01' and '10'.
'''

ENTRY = "bounded_automaton_histogram_string_count"

def brute(n, m, start, accepts, transitions, min_ones, max_ones):
    count = 0
    for code in range(2 ** n):
        s = start
        ones = 0
        for i in range(n):
            bit = (code >> (n - 1 - i)) & 1
            s = transitions[s][bit]
            ones += bit
        if ones >= min_ones and ones <= max_ones and s in accepts:
            count += 1
    return count

def gen_small(rng):
    edge = [
        (0, 1, 0, [0], [(0, 0)], 0, 0),
        (0, 1, 0, [], [(0, 0)], 0, 0),
        (1, 1, 0, [0], [(0, 0)], 0, 1),
        (1, 2, 0, [1], [(1, 0), (0, 1)], 0, 1),
        (2, 2, 0, [1], [(1, 0), (0, 1)], 1, 1),
        (3, 2, 0, [0, 1], [(0, 1), (1, 0)], 0, 3),
        (4, 3, 1, [2], [(0, 1), (2, 0), (1, 2)], 2, 2),
        (5, 2, 0, [0], [(1, 1), (0, 0)], 1, 2),
        (6, 3, 2, [0], [(1, 2), (2, 0), (0, 1)], 0, 6),
        (7, 2, 1, [1], [(0, 1), (1, 0)], 3, 5),
        (8, 4, 0, [3], [(1, 2), (2, 3), (3, 0), (0, 1)], 4, 4),
        (9, 2, 0, [1], [(0, 1), (1, 0)], 2, 7),
        (10, 3, 1, [0, 2], [(2, 0), (1, 1), (0, 2)], 5, 5),
        (11, 2, 0, [0], [(1, 0), (0, 1)], 0, 11),
        (12, 3, 0, [2], [(1, 2), (2, 0), (0, 1)], 6, 6),
    ]
    tuples = list(edge)
    while len(tuples) < 30:
        n = rng.randrange(0, 13)
        m = rng.randrange(1, 5)
        start = rng.randrange(m)
        accepts = sorted(set(rng.sample(range(m), rng.randrange(0, m + 1))))
        transitions = [(rng.randrange(m), rng.randrange(m)) for _ in range(m)]
        lo = rng.randrange(0, n + 1)
        hi = rng.randrange(lo, n + 1)
        tuples.append((n, m, start, accepts, transitions, lo, hi))
    return tuples

def gen_large(rng):
    tuples = []
    for lo, hi in [(1000, 1000), (0, 2000), (600, 1400)]:
        m = 6
        transitions = [(rng.randrange(m), rng.randrange(m)) for _ in range(m)]
        accepts = [0, m - 1]
        tuples.append((2000, m, 0, accepts, transitions, lo, hi))
    return tuples
