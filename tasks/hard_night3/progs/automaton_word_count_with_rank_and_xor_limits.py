import itertools

SPEC = '''Count accepted words by a deterministic finite automaton under length, lexicographic rank, and xor-budget limits.

Signature:
automaton_word_count_with_rank_and_xor_limits(alphabet_size, num_states, start, accepting, transitions, length, rank_limit, xor_budget)

Returns an integer: the number of words w = w_0 w_1 ... w_{length-1} over symbols 0..alphabet_size-1 such that:
1. DFA acceptance: starting from start and reading w_i in order, the final state is in accepting. transitions[state][symbol] is the next state.
2. Lexicographic rank limit: rank(w) = sum_{i=0}^{length-1} w_i * alphabet_size**(length-1-i); require rank(w) <= rank_limit.
3. XOR budget: xor(w) = w_0 XOR w_1 XOR ... XOR w_{length-1}, using integer bitwise xor; the empty xor is 0; require xor(w) <= xor_budget.

Input limits: alphabet_size in [2,8]; num_states in [1,64]; start in [0,num_states-1]; accepting is a list of states in [0,num_states-1]; transitions is num_states rows of alphabet_size values in [0,num_states-1]; length in [0,200]; rank_limit in [0, alphabet_size**length - 1]; xor_budget in [0,255]. The largest inputs must be solved in about one second.

Worked example: alphabet_size=2, num_states=2, start=0, accepting=[1], transitions=[[0,1],[0,0]], length=2, rank_limit=1, xor_budget=1. The only accepted word is "01" (rank 1, xor 1), so the return value is 1.'''

ENTRY = "automaton_word_count_with_rank_and_xor_limits"

def brute(alphabet_size, num_states, start, accepting, transitions, length, rank_limit, xor_budget):
    accepting_set = set(accepting)
    count = 0
    for word in itertools.product(range(alphabet_size), repeat=length):
        rank = 0
        for sym in word:
            rank = rank * alphabet_size + sym
        if rank > rank_limit:
            continue
        x = 0
        for sym in word:
            x ^= sym
        if x > xor_budget:
            continue
        state = start
        for sym in word:
            state = transitions[state][sym]
        if state in accepting_set:
            count += 1
    return count

def gen_small(rng):
    cases = [
        (2, 1, 0, [0], [[0, 0]], 0, 0, 0),
        (2, 1, 0, [], [[0, 0]], 0, 0, 0),
        (2, 2, 0, [1], [[0, 1], [0, 0]], 2, 1, 1),
        (2, 1, 0, [0], [[0, 0]], 1, 0, 0),
        (2, 1, 0, [0], [[0, 0]], 1, 1, 1),
        (2, 1, 0, [0], [[0, 0]], 3, 7, 1),
        (8, 2, 0, [0], [[0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0]], 2, 0, 0),
        (8, 2, 0, [0], [[0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0]], 2, 63, 7),
        (8, 2, 0, [1], [[0, 1, 0, 1, 0, 1, 0, 1], [1, 0, 1, 0, 1, 0, 1, 0]], 2, 0, 0),
        (3, 2, 0, [1], [[0, 1, 0], [1, 0, 1]], 2, 2, 3),
        (4, 3, 1, [2], [[0, 1, 2, 3], [3, 2, 1, 0], [1, 1, 1, 1]], 2, 5, 2),
        (2, 3, 0, [2], [[0, 1], [1, 2], [2, 0]], 3, 7, 1),
    ]
    while len(cases) < 30:
        k = rng.choice([2, 3, 4])
        m = rng.randint(1, 3)
        start = rng.randint(0, m - 1)
        accepting = [s for s in range(m) if rng.random() < 0.4]
        if not accepting and rng.random() < 0.5:
            accepting = [start]
        transitions = [[rng.randint(0, m - 1) for _ in range(k)] for _ in range(m)]
        n = rng.choice([0, 1, 2, 3])
        rank_limit = rng.randint(0, k ** n - 1)
        xor_budget = rng.randint(0, 7)
        cases.append((k, m, start, accepting, transitions, n, rank_limit, xor_budget))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        k = 8
        m = rng.randint(24, 64)
        start = rng.randint(0, m - 1)
        accepting = [s for s in range(m) if rng.random() < 0.5]
        if not accepting:
            accepting = [start]
        transitions = [[rng.randint(0, m - 1) for _ in range(k)] for _ in range(m)]
        n = 200
        rank_limit = rng.getrandbits(3 * n)
        xor_budget = rng.randint(0, 7)
        cases.append((k, m, start, accepting, transitions, n, rank_limit, xor_budget))
    return cases
