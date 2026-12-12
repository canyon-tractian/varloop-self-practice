import random
import itertools

SPEC = '''
suffix_automaton_minimal_reject_count

Signature:
suffix_automaton_minimal_reject_count(s, states, start, accepting, rejecting, transitions, n, c)

Return value:
An integer: the number of length-n words over the alphabet sorted(set(s)) whose transition sequence contains fewer than c rejecting transitions.

Definitions:
- alphabet = sorted(set(s)); each symbol is a one-character string.
- states is the number of automaton states, 0 through states-1.
- start is the initial state.
- accepting and rejecting are sorted lists of state ids.
- transitions is a complete list of triples (state, symbol, next_state): for every state and every symbol in alphabet, exactly one triple appears.
- A transition is rejecting when its next_state is in rejecting.
- A word w of length n is accepted by the transition sequence from start by following the transition for each symbol in order.
- The number of rejecting transitions in w is the number of symbols whose transition target is in rejecting.
- Count words w of length n such that that number is strictly less than c.

Rules:
- n and c are nonnegative integers.
- If c <= 0, return 0.
- If c > n, every length-n word has fewer than c rejecting transitions, so return len(alphabet) ** n.
- accepting does not affect the count.
- Input size limits: |s| <= 1000, alphabet size <= 4, states <= 30, n <= 5000, c <= 2.
- The three largest test cases must be solved in about one second total.

Worked example:
s = "ab", states = 3, start = 0, accepting = [1], rejecting = [2],
transitions = [(0, "a", 1), (0, "b", 2), (1, "a", 1), (1, "b", 2), (2, "a", 2), (2, "b", 2)],
n = 2, c = 1.
The alphabet is ["a", "b"]. Only "aa" has 0 rejecting transitions, so the return value is 1.
'''

ENTRY = "suffix_automaton_minimal_reject_count"

def brute(s, states, start, accepting, rejecting, transitions, n, c):
    alphabet = sorted(set(s))
    trans = {}
    for st, sym, nxt in transitions:
        trans[(st, sym)] = nxt
    rej = set(rejecting)
    count = 0
    for word in itertools.product(alphabet, repeat=n):
        cur = start
        rejects = 0
        for sym in word:
            nxt = trans[(cur, sym)]
            if nxt in rej:
                rejects += 1
            cur = nxt
        if rejects < c:
            count += 1
    return count

def gen_small(rng):
    tuples = [
        ("", 1, 0, [], [], [], 0, 1),
        ("", 1, 0, [], [], [], 0, 0),
        ("", 1, 0, [], [], [], 1, 1),
        ("a", 1, 0, [0], [], [(0, "a", 0)], 0, 1),
        ("a", 1, 0, [0], [], [(0, "a", 0)], 0, 0),
        ("a", 1, 0, [0], [0], [(0, "a", 0)], 2, 1),
        ("a", 1, 0, [0], [0], [(0, "a", 0)], 2, 3),
        ("ab", 2, 0, [1], [1], [(0, "a", 1), (0, "b", 1), (1, "a", 1), (1, "b", 1)], 1, 1),
        ("ab", 2, 0, [1], [1], [(0, "a", 1), (0, "b", 1), (1, "a", 1), (1, "b", 1)], 1, 2),
        ("ab", 2, 0, [1], [1], [(0, "a", 0), (0, "b", 1), (1, "a", 1), (1, "b", 1)], 2, 1),
    ]
    for _ in range(35):
        s = "".join(rng.choice("abc") for _ in range(rng.randint(1, 5)))
        alphabet = sorted(set(s))
        states = rng.randint(1, 4)
        start = rng.randrange(states)
        accepting = sorted(rng.sample(range(states), rng.randint(0, states)))
        rejecting = sorted(rng.sample(range(states), rng.randint(0, states)))
        transitions = [(st, sym, rng.randrange(states)) for st in range(states) for sym in alphabet]
        n = rng.randint(0, 3)
        c = rng.randint(0, 3)
        tuples.append((s, states, start, accepting, rejecting, transitions, n, c))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        alphabet = ["a", "b", "c", "d"]
        s = "".join(rng.choice(alphabet) for _ in range(1000))
        states = 30
        start = 0
        accepting = [0, 5, 10, 15, 20, 25]
        rejecting = [1, 6, 11, 16, 21, 26]
        transitions = [(st, sym, rng.randrange(states)) for st in range(states) for sym in alphabet]
        n = 5000
        c = 2
        tuples.append((s, states, start, accepting, rejecting, transitions, n, c))
    return tuples
