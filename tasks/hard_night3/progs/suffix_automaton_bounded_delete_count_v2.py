import random
import itertools

SPEC = '''
suffix_automaton_bounded_delete_count_v2(alphabet_size, max_length, bound, xor_budget, delete_limit, transitions, accepting, state_weights)

Count strings over alphabet {0, 1, ..., alphabet_size - 1} whose length is between 0 and max_length inclusive, satisfying all of the following:

1. Lexicographic bound: the string is lexicographically <= bound. Compare symbol by symbol; if one string is a prefix of the other, the shorter string is smaller; otherwise the first differing symbol decides.
2. Xor cost: xor of the symbol values, as integers, over all positions of the string, is <= xor_budget.
3. Bounded-deletion: transitions is a deterministic automaton with len(transitions) states. transitions[state][symbol] is the next state. state_weights has one nonnegative integer weight per state. For a string, sum state_weights[state] for every state visited, including the start state 0 and the state after each symbol. This sum must be <= delete_limit.
4. Acceptance: the final state after reading the whole string is in accepting.

Return the number of such strings as an integer.

Input limits: 2 <= alphabet_size <= 3; 0 <= max_length <= 22; 1 <= len(transitions) <= 8; bound length is between 0 and max_length; 0 <= xor_budget <= 15; 0 <= delete_limit <= 6; 0 <= state_weights[i] <= 2.

Worked example:
suffix_automaton_bounded_delete_count_v2(2, 1, "1", 1, 0, [[0, 1], [0, 1]], [1], [0, 0])
returns 1.
'''

ENTRY = "suffix_automaton_bounded_delete_count_v2"

def brute(alphabet_size, max_length, bound, xor_budget, delete_limit, transitions, accepting, state_weights):
    n = len(transitions)
    acc = set(accepting)
    count = 0
    for length in range(0, max_length + 1):
        for tup in itertools.product(range(alphabet_size), repeat=length):
            s = ''.join(str(v) for v in tup)
            i = 0
            lex_ok = True
            while i < len(s) and i < len(bound):
                if s[i] < bound[i]:
                    lex_ok = True
                    break
                if s[i] > bound[i]:
                    lex_ok = False
                    break
                i += 1
            else:
                lex_ok = len(s) <= len(bound)
            if not lex_ok:
                continue
            x = 0
            for v in tup:
                x ^= v
            if x > xor_budget:
                continue
            state = 0
            cost = state_weights[state]
            ok = cost <= delete_limit
            for v in tup:
                if not ok:
                    break
                state = transitions[state][v]
                cost += state_weights[state]
                if cost > delete_limit:
                    ok = False
            if ok and state in acc:
                count += 1
    return count

def gen_small(rng):
    tuples = [
        (2, 0, "", 0, 0, [[0, 0]], [0], [0]),
        (2, 0, "0", 0, 0, [[0, 0]], [0], [0]),
        (2, 1, "", 0, 0, [[0, 0]], [0], [0]),
        (2, 1, "1", 0, 0, [[0, 1], [0, 1]], [1], [0, 0]),
        (2, 1, "1", 1, 0, [[0, 1], [0, 1]], [1], [0, 0]),
        (2, 2, "1", 1, 0, [[0, 1], [0, 1]], [1], [0, 0]),
        (2, 2, "0", 0, 0, [[0, 1], [0, 1]], [1], [0, 0]),
        (2, 2, "01", 1, 0, [[0, 1], [1, 0]], [1], [0, 0]),
        (2, 2, "1", 0, 0, [[0, 1], [1, 0]], [1], [0, 0]),
        (2, 3, "10", 1, 0, [[0, 1], [1, 0]], [1], [0, 0]),
        (2, 2, "1", 1, 0, [[0, 1], [1, 0]], [0], [0, 0]),
        (2, 2, "1", 1, 0, [[0, 1], [1, 0]], [1], [1, 1]),
        (2, 2, "1", 1, 1, [[0, 1], [1, 0]], [1], [1, 1]),
        (2, 1, "0", 1, 0, [[0, 1], [0, 1]], [0], [0, 0]),
        (2, 1, "1", 1, 0, [[0, 0], [1, 1]], [1], [0, 0]),
        (2, 2, "11", 1, 0, [[0, 1], [1, 0]], [1], [0, 0]),
        (2, 2, "00", 0, 0, [[0, 1], [1, 0]], [0], [0, 0]),
        (2, 2, "1", 1, 0, [[0, 1], [0, 1], [1, 0]], [2], [0, 0, 0]),
        (2, 2, "1", 1, 0, [[0, 1], [0, 1], [1, 0]], [2], [0, 0, 1]),
        (2, 2, "1", 1, 1, [[0, 1], [0, 1], [1, 0]], [2], [0, 0, 1]),
        (2, 1, "1", 1, 0, [[0, 1], [0, 1], [1, 0]], [2], [0, 0, 0]),
        (2, 2, "1", 1, 0, [[0, 1], [0, 1], [1, 0]], [0, 1, 2], [0, 0, 0]),
        (2, 2, "1", 1, 0, [[0, 1], [0, 1], [1, 0]], [], [0, 0, 0]),
        (2, 2, "1", 1, 0, [[0, 1], [0, 1], [1, 0]], [2], [0, 0, 0]),
        (2, 3, "111", 1, 0, [[0, 1], [1, 0]], [1], [0, 0]),
    ]
    for _ in range(10):
        k = 2
        n = rng.randint(1, 3)
        L = rng.randint(0, 3)
        bound = ''.join(str(rng.randint(0, k - 1)) for _ in range(rng.randint(0, L)))
        xor_budget = rng.randint(0, 1)
        delete_limit = rng.randint(0, 2)
        transitions = [[rng.randint(0, n - 1) for _ in range(k)] for _ in range(n)]
        accepting = [i for i in range(n) if rng.random() < 0.5]
        if not accepting:
            accepting = [0]
        state_weights = [rng.randint(0, 1) for _ in range(n)]
        tuples.append((k, L, bound, xor_budget, delete_limit, transitions, accepting, state_weights))
    return tuples

def gen_large(rng):
    out = []
    for _ in range(3):
        k = 3
        n = 6
        L = 22
        bound = '2' * L
        xor_budget = 3
        delete_limit = 4
        transitions = [[rng.randrange(n) for _ in range(k)] for _ in range(n)]
        accepting = [n - 1]
        state_weights = [0, 1, 0, 1, 0, 1]
        out.append((k, L, bound, xor_budget, delete_limit, transitions, accepting, state_weights))
    return out
