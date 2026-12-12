import itertools

SPEC = '''
lex_kth_reachable_string_in_partial_automaton(alphabet, transitions, start, accepting, L, k)

Given a finite automaton over a fixed alphabet, return the kth lexicographic string among the automaton-reachable strings of length at most L.

Representation:
- alphabet: a list of single-character strings, sorted in lexicographic order. It may be empty.
- transitions: a list of length n, one dict per state. transitions[state][symbol] gives the next state if the transition exists; a missing key means the string cannot be read from that state.
- start: an integer state index.
- accepting: a list of length n of booleans; accepting[state] is True iff state is accepting.
- L: a nonnegative integer length bound.
- k: a positive integer.

A string is automaton-reachable iff it can be read from start and ends in an accepting state. The empty string has length 0 and is reachable iff start is accepting.

Lexicographic order is Python string order: compare characters left to right, and a shorter string that is a prefix of a longer string comes first.

Return the kth reachable string in that order. Return None if k < 1 or k is larger than the number of reachable strings of length at most L.

Input size limits: alphabet size at most 26, states at most 100, L at most 5000, and k may be a positive integer larger than 10^18. The number of reachable strings may be astronomically large. A correct solution must handle the largest allowed inputs in about a second.

Worked example:
alphabet = ["a", "b"]
transitions = [{"a": 1, "b": 2}, {"a": 1, "b": 2}, {"a": 2, "b": 2}]
start = 0
accepting = [False, True, False]
L = 2
k = 2
The reachable strings are "a" and "aa". In lexicographic order they are "a", "aa", so the function returns "aa".
'''

ENTRY = "lex_kth_reachable_string_in_partial_automaton"

def brute(alphabet, transitions, start, accepting, L, k):
    if k < 1:
        return None
    reachable = []
    for length in range(0, L + 1):
        for tup in itertools.product(alphabet, repeat=length):
            s = ''.join(tup)
            state = start
            ok = True
            for ch in s:
                d = transitions[state]
                if ch not in d:
                    ok = False
                    break
                state = d[ch]
            if ok and accepting[state]:
                reachable.append(s)
    reachable.sort()
    if k > len(reachable):
        return None
    return reachable[k - 1]

def gen_small(rng):
    small = [
        ([], [{}], 0, [True], 0, 1),
        ([], [{}], 0, [False], 0, 1),
        ([], [{}], 0, [True], 3, 1),
        (["a"], [{"a": 0}], 0, [True], 0, 1),
        (["a"], [{"a": 0}], 0, [True], 2, 3),
        (["a"], [{"a": 0}], 0, [False], 2, 1),
        (["a"], [{}], 0, [True], 2, 1),
        (["a", "b"], [{"a": 0, "b": 1}, {"a": 0, "b": 1}], 0, [True, False], 1, 1),
        (["a", "b"], [{"a": 0, "b": 1}, {"a": 0, "b": 1}], 0, [True, False], 1, 2),
        (["a", "b"], [{"a": 0, "b": 1}, {"a": 0, "b": 1}], 0, [True, False], 1, 3),
        (["a", "b"], [{"a": 0}, {"a": 0}], 0, [True, True], 2, 2),
        (["a", "b"], [{"a": 0, "b": 1}, {"a": 1, "b": 0}], 0, [False, True], 2, 1),
        (["a", "b"], [{"a": 0, "b": 1}, {"a": 1, "b": 0}], 0, [False, True], 2, 4),
        (["a", "b"], [{"a": 0, "b": 1}, {"a": 1, "b": 0}], 0, [False, True], 2, 5),
        (["a", "b"], [{"a": 0, "b": 1}, {"a": 1, "b": 0}], 0, [False, True], 2, 0),
        (["a", "b"], [{"a": 0, "b": 1}, {"a": 1, "b": 0}], 0, [False, True], 2, -1),
        (["a", "b", "c"], [{"a": 0, "b": 1, "c": 2}, {"a": 1, "b": 2, "c": 0}, {"a": 2, "b": 0, "c": 1}], 0, [False, False, True], 2, 1),
        (["a", "b", "c"], [{"a": 0, "b": 1, "c": 2}, {"a": 1, "b": 2, "c": 0}, {"a": 2, "b": 0, "c": 1}], 0, [False, False, True], 2, 10),
        (["a", "b"], [{"a": 0, "b": 1}, {"a": 0, "b": 1}, {"a": 0, "b": 1}], 2, [False, False, True], 2, 1),
        (["a", "b"], [{"a": 0, "b": 1}, {"a": 0, "b": 1}, {"a": 0, "b": 1}], 2, [False, False, True], 2, 2),
    ]
    for _ in range(35):
        n = rng.randint(1, 3)
        m = rng.randint(0, 2)
        alphabet = [chr(ord('a') + i) for i in range(m)]
        transitions = []
        for _ in range(n):
            d = {}
            for s in alphabet:
                if rng.random() < 0.75:
                    d[s] = rng.randint(0, n - 1)
            transitions.append(d)
        start = rng.randint(0, n - 1)
        accepting = [rng.random() < 0.4 for _ in range(n)]
        L = rng.randint(0, 2)
        k = rng.randint(1, 20)
        small.append((alphabet, transitions, start, accepting, L, k))
    return small

def gen_large(rng):
    alphabet = [chr(ord('a') + i) for i in range(26)]
    n = 100
    transitions = []
    for i in range(n):
        d = {}
        for j, s in enumerate(alphabet):
            d[s] = (i + j + 1) % n
        transitions.append(d)
    accepting = [i % 3 == 0 for i in range(n)]
    return [
        (alphabet, transitions, 0, accepting, 5000, 1),
        (alphabet, transitions, 7, accepting, 5000, 10 ** 18),
        (alphabet, transitions, 99, accepting, 5000, 10 ** 18 + 5),
    ]
