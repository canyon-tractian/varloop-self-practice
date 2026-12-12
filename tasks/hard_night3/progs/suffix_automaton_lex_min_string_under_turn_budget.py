import itertools

SPEC = '''
suffix_automaton_lex_min_string_under_turn_budget(pattern: str, forbidden: list[str], n: int, budget: int, alphabet: list[str]) -> str

Build the prefix trie of `pattern`: states are prefixes of `pattern`, including the empty prefix, and there is one dead state. Simulate a candidate string from the empty state. For each character `c`, if `current + c` is a prefix of `pattern`, move to `current + c` and increment the transition count by 1; otherwise enter the dead state and stop counting transitions. Characters after the first failure are ignored for transition counting. A candidate is budget-valid iff this transition count is at most `budget`.

A candidate is valid iff it is nonempty, has length at most `n`, contains no forbidden string as a substring, and is budget-valid. Return the valid string that is smallest in the order: first by length, then by lexicographic order using the given `alphabet` order. If no nonempty valid string exists, return "".

Input limits: `alphabet` has 1 to 4 distinct lowercase letters; `pattern` has length at most 200; `forbidden` has at most 10 nonempty strings, each of length at most 5 over `alphabet`; `n` is between 0 and 30; `budget` is between 0 and `n`. Largest cases must be solvable in about a second.

Worked example:
pattern="ab", forbidden=["a"], n=2, budget=1, alphabet=["a","b"]
Output: "b"
Reason: "a" is forbidden; "b" has transition count 0, avoids "a", and is the lexicographically smallest nonempty candidate.
'''

ENTRY = "suffix_automaton_lex_min_string_under_turn_budget"

def brute(pattern, forbidden, n, budget, alphabet):
    def transition_count(s):
        state = ''
        count = 0
        for ch in s:
            nxt = state + ch
            if pattern.startswith(nxt):
                state = nxt
                count += 1
            else:
                break
        return count

    for length in range(1, n + 1):
        for tup in itertools.product(alphabet, repeat=length):
            s = ''.join(tup)
            if any(f in s for f in forbidden):
                continue
            if transition_count(s) <= budget:
                return s
    return ''

def gen_small(rng):
    A = ['a', 'b']
    B = ['a', 'b', 'c']
    return [
        ('', [], 0, 0, A),
        ('', [], 2, 0, A),
        ('ab', [], 0, 0, A),
        ('ab', [], 1, 0, A),
        ('ab', [], 1, 1, A),
        ('ab', [], 2, 1, A),
        ('ab', [], 2, 2, A),
        ('ab', ['a'], 2, 2, A),
        ('ab', ['ab'], 2, 2, A),
        ('ab', ['ba'], 2, 2, A),
        ('abc', ['bc'], 3, 3, B),
        ('abc', ['abc'], 3, 3, B),
        ('abc', ['abc'], 2, 2, B),
        ('abc', [], 3, 1, B),
        ('abc', [], 3, 2, B),
        ('abc', [], 3, 3, B),
        ('aa', ['aa'], 2, 2, A),
        ('aa', ['aa'], 1, 1, A),
        ('aa', [], 2, 1, A),
        ('aa', [], 2, 2, A),
        ('ab', ['a', 'b'], 2, 2, A),
        ('ab', ['a', 'b'], 1, 1, A),
        ('ab', ['a', 'b'], 0, 0, A),
        ('abc', ['a', 'b', 'c'], 3, 3, B),
        ('abc', ['a', 'b', 'c'], 2, 2, B),
        ('abc', ['a', 'b', 'c'], 1, 1, B),
        ('abc', ['a', 'b', 'c'], 0, 0, B),
        ('abc', ['ab', 'bc'], 3, 3, B),
        ('abc', ['ab', 'bc'], 2, 2, B),
        ('abc', ['ab', 'bc'], 1, 1, B),
    ]

def gen_large(rng):
    alphabet = ['a', 'b', 'c', 'd']
    pattern = ''.join(alphabet[(i * 5 + 2) % 4] for i in range(200))
    forbidden = []
    while len(forbidden) < 10:
        s = ''.join(rng.choice(alphabet) for _ in range(5))
        if s not in forbidden:
            forbidden.append(s)
    return [
        (pattern, forbidden, 30, 15, alphabet),
        (pattern[::-1], forbidden, 30, 10, alphabet),
        (pattern, forbidden, 30, 30, alphabet),
    ]
