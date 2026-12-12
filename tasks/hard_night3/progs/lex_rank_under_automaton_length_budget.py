SPEC = '''
lex_rank_under_automaton_length_budget(automaton, L, bound, mod)

Count binary strings s over alphabet {'0', '1'} such that:
  1. len(s) <= L,
  2. s is accepted by the given deterministic complete automaton, and
  3. s is lexicographically smaller than bound.

The automaton argument is a dict with keys:
  "states": list of state ids, exactly 0..n-1,
  "start": start state id,
  "accept": list of accepting state ids,
  "transitions": dict mapping (state_id, symbol) -> next_state_id, where symbol is '0' or '1'.

Transitions are complete: every state has exactly one transition for '0' and one for '1'.

Lexicographic order is the usual binary-string order: compare from left to right; a shorter string that is a prefix of a longer string is smaller. The empty string is a valid string.

Return the number of such strings modulo mod. mod is a prime.

Input size limits:
  1 <= n <= 160,
  0 <= L <= 250000,
  0 <= len(bound) <= 48,
  mod is a prime not exceeding 999983.
A correct solution must handle the largest sizes in about a second.

Worked example:
automaton = {"states": [0, 1], "start": 0, "accept": [1],
             "transitions": {(0, '0'): 0, (0, '1'): 1,
                             (1, '0'): 0, (1, '1'): 1}}
lex_rank_under_automaton_length_budget(automaton, 2, "10", 1000003) == 2
'''

ENTRY = "lex_rank_under_automaton_length_budget"

def brute(automaton, L, bound, mod):
    states = list(automaton["states"])
    start = automaton["start"]
    accept = set(automaton["accept"])
    trans = automaton["transitions"]

    def simulate(s):
        state = start
        for ch in s:
            state = trans[(state, ch)]
        return state

    count = 0
    for length in range(0, L + 1):
        for tup in itertools.product("01", repeat=length):
            s = "".join(tup)
            if simulate(s) in accept and s < bound:
                count += 1
    return count % mod

def gen_small(rng):
    edge = [
        ({"states": [0], "start": 0, "accept": [0],
          "transitions": {(0, "0"): 0, (0, "1"): 0}}, 0, "", 7),
        ({"states": [0], "start": 0, "accept": [0],
          "transitions": {(0, "0"): 0, (0, "1"): 0}}, 0, "0", 7),
        ({"states": [0], "start": 0, "accept": [],
          "transitions": {(0, "0"): 0, (0, "1"): 0}}, 2, "1", 5),
        ({"states": [0, 1], "start": 0, "accept": [1],
          "transitions": {(0, "0"): 1, (0, "1"): 0,
                          (1, "0"): 0, (1, "1"): 0}}, 1, "00", 7),
        ({"states": [0, 1], "start": 0, "accept": [1],
          "transitions": {(0, "0"): 0, (0, "1"): 1,
                          (1, "0"): 0, (1, "1"): 1}}, 2, "1", 5),
        ({"states": [0, 1], "start": 0, "accept": [1],
          "transitions": {(0, "0"): 0, (0, "1"): 1,
                          (1, "0"): 0, (1, "1"): 1}}, 2, "01", 7),
        ({"states": [0], "start": 0, "accept": [0],
          "transitions": {(0, "0"): 0, (0, "1"): 0}}, 0, "1", 2),
        ({"states": [0], "start": 0, "accept": [0],
          "transitions": {(0, "0"): 0, (0, "1"): 0}}, 0, "", 2),
        ({"states": [0], "start": 0, "accept": [],
          "transitions": {(0, "0"): 0, (0, "1"): 0}}, 2, "1", 3),
        ({"states": [0], "start": 0, "accept": [0],
          "transitions": {(0, "0"): 0, (0, "1"): 0}}, 1, "0", 5),
        ({"states": [0, 1], "start": 0, "accept": [0],
          "transitions": {(0, "0"): 0, (0, "1"): 1,
                          (1, "0"): 1, (1, "1"): 0}}, 2, "", 11),
        ({"states": [0, 1, 2], "start": 2, "accept": [2],
          "transitions": {(0, "0"): 0, (0, "1"): 1,
                          (1, "0"): 2, (1, "1"): 0,
                          (2, "0"): 1, (2, "1"): 2}}, 3, "111", 13),
    ]
    tuples = list(edge)
    while len(tuples) < 30:
        n = rng.randint(1, 3)
        start = rng.randint(0, n - 1)
        accept = [i for i in range(n) if rng.random() < 0.4]
        trans = {}
        for state in range(n):
            for sym in "01":
                trans[(state, sym)] = rng.randint(0, n - 1)
        L = rng.randint(0, 3)
        m = rng.randint(0, 3)
        bound = "".join(rng.choice("01") for _ in range(m))
        mod = rng.choice([2, 3, 5, 7, 11, 13, 101])
        tuples.append(({"states": list(range(n)), "start": start,
                        "accept": accept, "transitions": trans},
                       L, bound, mod))
    return tuples[:30]

def gen_large(rng):
    n = 160
    L = 250000
    m = 48
    mod = 999983
    tuples = []
    for _ in range(3):
        trans = {}
        for state in range(n):
            for sym in "01":
                bit = 1 if sym == "1" else 0
                trans[(state, sym)] = (2 * state + bit) % n
        accept = [rng.randint(0, n - 1) for _ in range(5)]
        bound = "".join(rng.choice("01") for _ in range(m))
        tuples.append(({"states": list(range(n)), "start": 0,
                        "accept": accept, "transitions": trans},
                       L, bound, mod))
    return tuples
