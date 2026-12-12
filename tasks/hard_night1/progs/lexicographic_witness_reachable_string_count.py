import itertools

SPEC = '''
Task: lexicographic_witness_reachable_string_count

Define lexicographic_witness_reachable_string_count(alphabet, transitions, start, bound, L).

Inputs:
- alphabet: a string of unique symbols, length 1..26. Lexicographic order is the order symbols appear in alphabet.
- transitions: a list of length n (1..300). transitions[i] is a dict mapping a symbol in alphabet to a next state index 0..n-1. A missing symbol means there is no transition from state i on that symbol.
- start: integer state index 0..n-1.
- bound: a string over alphabet, length 0..60.
- L: integer 0..60.

Reachable means there is a path from start following transitions whose label is the string. The empty string is reachable from start.

Lexicographic order: compare strings left to right by alphabet order. If one string is a prefix of the other, the shorter string is smaller.

Return the number of strings s over alphabet such that len(s) <= L, s is reachable from start, and s is lexicographically smaller than bound. The empty string is included when it satisfies these conditions.

Constraints: |alphabet| <= 26, len(transitions) <= 300, 0 <= L <= 60, len(bound) <= 60. The largest cases (26 symbols, 300 states, L=60, bound length 60) must be handled in about a second.

Worked example:
alphabet = "ab"
transitions = [{"a": 1, "b": 2}, {"a": 1, "b": 1}, {"a": 2, "b": 2}]
start = 0
bound = "aa"
L = 2
Return 2: the empty string and "a" are reachable and lexicographically smaller than "aa"; "a" is a prefix of "aa", and no length-2 string is smaller than "aa".
'''

ENTRY = "lexicographic_witness_reachable_string_count"

def brute(alphabet, transitions, start, bound, L):
    order = {ch: i for i, ch in enumerate(alphabet)}

    def lex_lt(s, t):
        for i in range(min(len(s), len(t))):
            if order[s[i]] != order[t[i]]:
                return order[s[i]] < order[t[i]]
        return len(s) < len(t)

    def reachable(s):
        state = start
        for ch in s:
            nxt = transitions[state].get(ch)
            if nxt is None:
                return False
            state = nxt
        return True

    total = 0
    for length in range(L + 1):
        for tup in itertools.product(alphabet, repeat=length):
            s = "".join(tup)
            if lex_lt(s, bound) and reachable(s):
                total += 1
    return total

def gen_small(rng):
    edge_cases = [
        ("a", [{"a": 0}], 0, "", 0),
        ("a", [{"a": 0}], 0, "a", 0),
        ("a", [{"a": 0}], 0, "a", 1),
        ("a", [{"a": 0}], 0, "aa", 1),
        ("a", [{}], 0, "a", 2),
        ("ab", [{"a": 1, "b": 2}, {"a": 1, "b": 1}, {"a": 2, "b": 2}], 0, "aa", 2),
        ("ab", [{"a": 0, "b": 0}], 0, "a", 2),
        ("ab", [{"a": 0, "b": 0}], 0, "ab", 1),
        ("ab", [{"a": 0, "b": 0}], 0, "ba", 2),
        ("ab", [{"a": 0}, {"b": 0}], 0, "b", 1),
        ("abc", [{"a": 0, "b": 1, "c": 2}, {"a": 0, "b": 1, "c": 2}, {"a": 0, "b": 1, "c": 2}], 0, "b", 1),
        ("abc", [{"a": 0, "b": 1, "c": 2}, {"a": 0, "b": 1, "c": 2}, {"a": 0, "b": 1, "c": 2}], 0, "a", 2),
        ("ab", [{"a": 1}, {"b": 0}], 0, "ab", 2),
        ("ab", [{"a": 1, "b": 1}, {"a": 0, "b": 0}], 1, "a", 1),
        ("abc", [{"a": 2, "b": 2, "c": 2}, {"a": 1, "b": 1, "c": 1}, {"a": 0, "b": 0, "c": 0}], 0, "c", 1),
    ]
    cases = list(edge_cases)
    while len(cases) < 30:
        m = rng.randint(1, 3)
        alphabet = "abc"[:m]
        n = rng.randint(1, 3)
        transitions = []
        for _ in range(n):
            d = {}
            for ch in alphabet:
                if rng.random() < 0.75:
                    d[ch] = rng.randint(0, n - 1)
            transitions.append(d)
        start = rng.randint(0, n - 1)
        bound = "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 3)))
        L = rng.randint(0, 3)
        cases.append((alphabet, transitions, start, bound, L))
    return cases

def gen_large(rng):
    cases = []
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    for _ in range(3):
        n = 300
        transitions = []
        for _ in range(n):
            d = {}
            for ch in alphabet:
                d[ch] = rng.randrange(n)
            transitions.append(d)
        start = rng.randrange(n)
        bound = "".join(rng.choice(alphabet) for _ in range(60))
        L = 60
        cases.append((alphabet, transitions, start, bound, L))
    return cases
