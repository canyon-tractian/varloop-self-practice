import itertools

SPEC = '''
automaton_shortest_script_budget_count(alphabet, transitions, initial, accepting, template, max_len, budget)

alphabet: list of symbols, size at most 2.
transitions: dict mapping (state, symbol) -> state, complete for every state and symbol.
initial: initial state id.
accepting: list of accepting state ids.
template: string, length at most 18.
max_len: integer, at most 22.
budget: integer, at most 2.

Return the number of words w over alphabet such that:
1. length(w) <= max_len;
2. w is accepted by the DFA;
3. edit distance(w, template) is equal to the minimum edit distance achievable by any accepted word of length <= max_len;
4. that minimum distance is <= budget.

Edit distance is Levenshtein distance. If no accepted word exists, or the minimum distance exceeds budget, return 0.

Input size limits: alphabet size <= 2, states <= 40, template length <= 18, max_len <= 22, budget <= 2. The largest allowed inputs must be handled in about a second.

Worked example:
alphabet = ['a', 'b']
transitions = {(0, 'a'): 1, (1, 'a'): 2, (0, 'b'): 0, (1, 'b'): 0, (2, 'a'): 2, (2, 'b'): 2}
initial = 0
accepting = [2]
template = 'aa'
max_len = 2
budget = 0
Returns 1, because only 'aa' is accepted and its edit distance to 'aa' is 0.
'''

ENTRY = "automaton_shortest_script_budget_count"

def brute(alphabet, transitions, initial, accepting, template, max_len, budget):
    acc = set(accepting)

    def lev(a, b):
        n, m = len(a), len(b)
        dp = [list(range(m + 1))]
        for i in range(1, n + 1):
            row = [i] + [0] * m
            prev = dp[-1]
            for j in range(1, m + 1):
                cost = 0 if a[i - 1] == b[j - 1] else 1
                row[j] = min(row[j - 1] + 1, prev[j] + 1, prev[j - 1] + cost)
            dp.append(row)
        return dp[-1][m]

    best = None
    count = 0
    for length in range(0, max_len + 1):
        for word_tuple in itertools.product(alphabet, repeat=length):
            word = ''.join(word_tuple)
            state = initial
            for ch in word:
                state = transitions[(state, ch)]
            if state not in acc:
                continue
            d = lev(word, template)
            if best is None or d < best:
                best = d
                count = 1
            elif d == best:
                count += 1
    if best is None or best > budget:
        return 0
    return count

def gen_small(rng):
    tuples = [
        (['a'], {(0, 'a'): 1, (1, 'a'): 1}, 0, [0], '', 0, 0),
        (['a'], {(0, 'a'): 1, (1, 'a'): 1}, 0, [1], '', 0, 0),
        (['a', 'b'], {(0, 'a'): 1, (0, 'b'): 0, (1, 'a'): 1, (1, 'b'): 1}, 0, [1], 'a', 1, 0),
        (['a', 'b'], {(0, 'a'): 1, (1, 'b'): 2, (0, 'b'): 0, (1, 'a'): 0, (2, 'a'): 2, (2, 'b'): 2}, 0, [2], 'ab', 2, 0),
        (['a', 'b'], {(0, 'a'): 1, (1, 'a'): 2, (0, 'b'): 3, (3, 'b'): 2, (1, 'b'): 0, (3, 'a'): 0, (2, 'a'): 2, (2, 'b'): 2}, 0, [2], 'ab', 2, 1),
        (['a', 'b'], {(0, 'a'): 1, (1, 'a'): 2, (0, 'b'): 3, (3, 'b'): 2, (1, 'b'): 0, (3, 'a'): 0, (2, 'a'): 2, (2, 'b'): 2}, 0, [2], 'ab', 2, 0),
        (['a'], {(0, 'a'): 1, (1, 'a'): 2, (2, 'a'): 2}, 0, [2], 'aa', 2, 0),
        (['a'], {(0, 'a'): 0}, 0, [0], 'a', 0, 0),
        (['a', 'b'], {(0, 'a'): 1, (0, 'b'): 1, (1, 'a'): 1, (1, 'b'): 1}, 0, [1], 'a', 1, 0),
        (['a', 'b'], {(0, 'a'): 1, (1, 'a'): 2, (0, 'b'): 3, (3, 'b'): 2, (1, 'b'): 0, (3, 'a'): 0, (2, 'a'): 2, (2, 'b'): 2}, 0, [2], 'aa', 2, 0),
        (['a', 'b'], {(0, 'a'): 1, (1, 'a'): 2, (0, 'b'): 3, (3, 'b'): 2, (1, 'b'): 0, (3, 'a'): 0, (2, 'a'): 2, (2, 'b'): 2}, 0, [2], 'ab', 2, 2),
        (['a', 'b'], {(0, 'a'): 0, (0, 'b'): 0}, 0, [0], 'ab', 2, 2),
    ]
    while len(tuples) < 30:
        alphabet = ['a', 'b']
        states = [0, 1, 2]
        transitions = {(s, ch): rng.randrange(3) for s in states for ch in alphabet}
        accepting = [s for s in states if rng.random() < 0.4]
        if not accepting:
            accepting = [2]
        template = ''.join(rng.choice(alphabet) for _ in range(rng.randint(0, 2)))
        max_len = rng.randint(0, 3)
        budget = rng.randint(0, 2)
        tuples.append((alphabet, transitions, 0, accepting, template, max_len, budget))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        alphabet = ['a', 'b']
        template = ''.join(rng.choice(alphabet) for _ in range(18))
        states = list(range(40))
        transitions = {}
        for s in states:
            for ch in alphabet:
                if s < len(template):
                    transitions[(s, ch)] = s + 1 if ch == template[s] else 19
                elif s == len(template):
                    transitions[(s, ch)] = s
                else:
                    transitions[(s, ch)] = 19
        tuples.append((alphabet, transitions, 0, [len(template)], template, 22, 2))
    return tuples
