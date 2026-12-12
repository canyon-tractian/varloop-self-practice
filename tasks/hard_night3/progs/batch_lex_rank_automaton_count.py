SPEC = '''
batch_lex_rank_automaton_count(alphabet, transitions, start, accept, bound, max_len)

You are given a deterministic finite automaton over a fixed alphabet and a bound string. Count the strings s such that:
- len(s) <= max_len;
- s is accepted by the automaton;
- s is lexicographically smaller than bound.

Lexicographic order is the usual one: compare characters left to right; if one string is a prefix of the other, the shorter string is smaller.

Arguments:
- alphabet: a nonempty list of distinct single-character strings, already sorted in lexicographic order.
- transitions: a list of lists transitions[state][symbol_index] = next_state.
- start: integer state index.
- accept: list of integer state indices that are accepting.
- bound: string over alphabet, possibly empty.
- max_len: nonnegative integer.

Return value:
- an integer: the number of accepted strings s with len(s) <= max_len and s < bound.

Rules:
- The empty string is allowed when max_len >= 0.
- The empty string is lexicographically smaller than every nonempty bound.
- A string equal to bound is not counted.
- Strings longer than bound can still be counted only if they differ from bound before the end of bound and are smaller at the first differing position.

Input limits:
- 2 <= len(alphabet) <= 3.
- 2 <= number of states <= 80.
- 0 <= len(bound) <= 200.
- 0 <= max_len <= 200.
- All arguments are plain Python literals.

Worked example:
alphabet = ['a', 'b']
transitions = [[0, 1], [1, 0]]
start = 0
accept = [0]
bound = 'b'
max_len = 1
Return 2: the empty string and 'a' are accepted and lexicographically smaller than 'b'.
'''

ENTRY = "batch_lex_rank_automaton_count"

def brute(alphabet, transitions, start, accept, bound, max_len):
    accept_set = set(accept)
    count = 0
    for n in range(0, max_len + 1):
        for tup in itertools.product(alphabet, repeat=n):
            s = ''.join(tup)
            if not (s < bound):
                continue
            q = start
            for ch in s:
                j = alphabet.index(ch)
                q = transitions[q][j]
            if q in accept_set:
                count += 1
    return count

def gen_small(rng):
    tuples = [
        (['a'], [[0]], 0, [0], '', 0),
        (['a'], [[0]], 0, [0], '', 2),
        (['a', 'b'], [[0, 1], [1, 0]], 0, [0], '', 2),
        (['a', 'b'], [[0, 1], [1, 0]], 0, [0], 'a', 0),
        (['a', 'b'], [[0, 1], [1, 0]], 0, [0], 'a', 1),
        (['a', 'b'], [[0, 1], [1, 0]], 0, [0], 'ab', 2),
        (['a', 'b'], [[0, 1], [1, 0]], 0, [0], 'aa', 2),
        (['a', 'b'], [[0, 1], [1, 0]], 0, [1], 'b', 1),
        (['a', 'b'], [[0, 1], [1, 0]], 0, [0], 'a', 3),
        (['a', 'b', 'c'], [[0, 1, 2], [1, 0, 1], [2, 1, 0]], 0, [0, 2], 'b', 2),
    ]
    while len(tuples) < 30:
        k = rng.choice([2, 3])
        alphabet = [chr(ord('a') + i) for i in range(k)]
        n = rng.randint(2, 4)
        transitions = [[rng.randrange(n) for _ in alphabet] for _ in range(n)]
        start = rng.randrange(n)
        accept = [i for i in range(n) if rng.random() < 0.4]
        if not accept and rng.random() < 0.5:
            accept = [start]
        m = rng.randint(0, 3)
        bound = ''.join(rng.choice(alphabet) for _ in range(m))
        max_len = rng.randint(0, 3)
        tuples.append((alphabet, transitions, start, accept, bound, max_len))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        alphabet = ['a', 'b', 'c']
        n = 80
        transitions = [[rng.randrange(n) for _ in alphabet] for _ in range(n)]
        start = 0
        accept = sorted(set(rng.randrange(n) for _ in range(5)))
        bound = ''.join(rng.choice(alphabet) for _ in range(200))
        max_len = 200
        tuples.append((alphabet, transitions, start, accept, bound, max_len))
    return tuples
