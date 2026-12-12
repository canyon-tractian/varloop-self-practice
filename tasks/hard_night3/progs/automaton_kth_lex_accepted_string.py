import random
import itertools

SPEC = '''
automaton_kth_lex_accepted_string(states, alphabet, start, accept, transitions, L, k)

Given a deterministic finite automaton, a length bound L, and a 1-based index k, return the kth lexicographically accepted string among all strings over alphabet whose length is at most L.

Arguments:
- states: list of integer state ids, length n.
- alphabet: list of distinct one-character strings, sorted lexicographically.
- start: integer state id.
- accept: list of booleans, length n; accept[i] is True iff state i is accepting.
- transitions: dict mapping (state_id, symbol) -> next_state_id. It is complete: every (state_id, symbol) pair has exactly one entry.
- L: nonnegative integer length bound. The empty string is considered when L >= 0.
- k: positive integer index into the accepted strings.

Return value:
- The kth accepted string in lexicographic order, using standard Python string ordering: a shorter string that is a prefix of another string comes first. Symbols are ordered as given by alphabet.
- If k is larger than the number of accepted strings, return None.

Input size limits:
- 1 <= n <= 80.
- 1 <= len(alphabet) <= 4.
- 0 <= L <= 40.
- 1 <= k <= 10**18.
- The solution must handle the largest allowed inputs in about a second.

Worked example:
states = [0, 1]
alphabet = ['a', 'b']
start = 0
accept = [True, False]
transitions = {(0, 'a'): 1, (0, 'b'): 0, (1, 'a'): 0, (1, 'b'): 1}
L = 1
k = 2
returns 'b'
'''

ENTRY = "automaton_kth_lex_accepted_string"

def brute(states, alphabet, start, accept, transitions, L, k):
    all_strings = []
    for length in range(L + 1):
        for tup in itertools.product(alphabet, repeat=length):
            all_strings.append(''.join(tup))
    accepted = []
    for s in sorted(all_strings):
        state = start
        for ch in s:
            state = transitions[(state, ch)]
        if accept[state]:
            accepted.append(s)
    if k < 1 or k > len(accepted):
        return None
    return accepted[k - 1]

def gen_small(rng):
    tuples = [
        ([0], ['a'], 0, [True], {(0, 'a'): 0}, 0, 1),
        ([0], ['a'], 0, [True], {(0, 'a'): 0}, 0, 2),
        ([0], ['a'], 0, [False], {(0, 'a'): 0}, 2, 1),
        ([0, 1], ['a', 'b'], 0, [True, False], {(0, 'a'): 1, (0, 'b'): 0, (1, 'a'): 0, (1, 'b'): 1}, 1, 2),
        ([0, 1], ['a'], 0, [True, True], {(0, 'a'): 1, (1, 'a'): 0}, 2, 3),
        ([0], ['a'], 0, [True], {(0, 'a'): 0}, 3, 4),
        ([0, 1], ['a'], 0, [False, True], {(0, 'a'): 1, (1, 'a'): 1}, 1, 1),
        ([0], ['a', 'b'], 0, [True], {(0, 'a'): 0, (0, 'b'): 0}, 1, 3),
        ([0, 1], ['a', 'b'], 0, [False, True], {(0, 'a'): 1, (0, 'b'): 1, (1, 'a'): 0, (1, 'b'): 0}, 1, 1),
        ([0, 1], ['a', 'b'], 0, [True, False], {(0, 'a'): 1, (0, 'b'): 1, (1, 'a'): 0, (1, 'b'): 0}, 2, 1),
        ([0, 1], ['a', 'b'], 0, [True, False], {(0, 'a'): 1, (0, 'b'): 0, (1, 'a'): 0, (1, 'b'): 1}, 2, 2),
        ([0], ['a', 'b'], 0, [True], {(0, 'a'): 0, (0, 'b'): 0}, 2, 5),
        ([0, 1], ['a', 'b'], 0, [False, False], {(0, 'a'): 1, (0, 'b'): 1, (1, 'a'): 0, (1, 'b'): 0}, 2, 1),
        ([0, 1, 2], ['a'], 2, [False, False, True], {(0, 'a'): 1, (1, 'a'): 2, (2, 'a'): 0}, 2, 1),
    ]
    for _ in range(20):
        n = rng.randint(1, 3)
        alphabet = ['a', 'b'][:rng.randint(1, 2)]
        start = rng.randrange(n)
        accept = [rng.random() < 0.5 for _ in range(n)]
        transitions = {(s, sym): rng.randrange(n) for s in range(n) for sym in alphabet}
        L = rng.randint(0, 2)
        k = rng.randint(1, 5)
        tuples.append((list(range(n)), alphabet, start, accept, transitions, L, k))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 80
        alphabet = ['a', 'b', 'c', 'd']
        start = rng.randrange(n)
        accept = [rng.random() < 0.35 for _ in range(n)]
        transitions = {(s, sym): rng.randrange(n) for s in range(n) for sym in alphabet}
        L = 40
        k = 10**15 + rng.randint(0, 10**6)
        tuples.append((list(range(n)), alphabet, start, accept, transitions, L, k))
    return tuples
