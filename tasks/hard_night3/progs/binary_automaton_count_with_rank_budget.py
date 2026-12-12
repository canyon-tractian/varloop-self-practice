import random
import itertools

SPEC = '''binary_automaton_count_with_rank_budget(num_states, start, accepting, transitions, n, B)

Alphabet is {0, 1}. A string of length n is a tuple/list of n bits. Lexicographic order on binary strings of fixed length n is the same as numeric order of their binary values. For string w, rank(w) = int(w, 2), with rank("") = 0 when n = 0.

The automaton is deterministic and complete: num_states is m (1 <= m <= 10), start is a state in [0, m), accepting is a list of accepting states, and transitions is a list of m lists, each of length 2, where transitions[s][b] is the next state after state s and bit b.

Return the number of accepted strings w of length n such that rank(w) <= B.

Rules:
- n is an integer with 0 <= n <= 5000.
- B is an integer with 0 <= B < 2^n.
- All arguments are plain Python literals.
- The solution must handle the largest allowed inputs (n = 5000, m = 10, B up to 2^5000 - 1) in about a second.

Worked example:
binary_automaton_count_with_rank_budget(2, 0, [1], [[0, 1], [1, 0]], 2, 2)
returns 2.
The strings are 00 (rank 0, ends in 0), 01 (rank 1, ends in 1), 10 (rank 2, ends in 1), and 11 (rank 3, ends in 0). The accepted strings with rank <= 2 are 01 and 10.
'''

ENTRY = "binary_automaton_count_with_rank_budget"

def brute(num_states, start, accepting, transitions, n, B):
    acc = set(accepting)
    count = 0
    for bits in itertools.product((0, 1), repeat=n):
        w = ''.join(str(b) for b in bits)
        rank = int(w, 2) if n else 0
        if rank > B:
            continue
        s = start
        for b in bits:
            s = transitions[s][b]
        if s in acc:
            count += 1
    return count

def gen_small(rng):
    cases = [
        (1, 0, [0], [[0, 0]], 0, 0),
        (1, 0, [], [[0, 0]], 0, 0),
        (2, 0, [1], [[0, 1], [1, 0]], 2, 2),
        (2, 0, [1], [[0, 1], [1, 0]], 2, 1),
        (2, 0, [1], [[0, 1], [1, 0]], 2, 3),
        (2, 0, [0], [[0, 1], [1, 0]], 2, 3),
        (2, 0, [0, 1], [[0, 1], [1, 0]], 2, 3),
        (2, 0, [1], [[0, 1], [1, 0]], 1, 0),
        (2, 0, [1], [[0, 1], [1, 0]], 1, 1),
        (3, 1, [2], [[0, 1], [2, 0], [1, 2]], 3, 5),
        (2, 1, [0], [[1, 0], [0, 1]], 2, 2),
        (2, 1, [0], [[1, 0], [0, 1]], 2, 3),
        (2, 1, [1], [[1, 0], [0, 1]], 2, 3),
        (2, 0, [0], [[0, 0], [1, 1]], 3, 7),
        (2, 0, [1], [[0, 0], [1, 1]], 3, 7),
        (2, 0, [0, 1], [[0, 0], [1, 1]], 3, 7),
        (2, 0, [1], [[1, 1], [0, 0]], 2, 3),
        (2, 0, [0], [[1, 1], [0, 0]], 2, 3),
    ]
    for _ in range(12):
        m = rng.randint(1, 3)
        n = rng.randint(0, 5)
        start = rng.randrange(m)
        accepting = [s for s in range(m) if rng.random() < 0.5]
        transitions = [[rng.randrange(m), rng.randrange(m)] for _ in range(m)]
        B = rng.randrange(0, 2 ** n)
        cases.append((m, start, accepting, transitions, n, B))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        m = 10
        n = 5000
        start = rng.randrange(m)
        accepting = [s for s in range(m) if rng.random() < 0.4]
        transitions = [[rng.randrange(m), rng.randrange(m)] for _ in range(m)]
        B = rng.getrandbits(n)
        cases.append((m, start, accepting, transitions, n, B))
    return cases
