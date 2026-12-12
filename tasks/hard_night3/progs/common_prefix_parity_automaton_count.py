import random
import itertools

SPEC = '''
common_prefix_parity_automaton_count(n, t, dfa_a, dfa_b)

Count binary strings w of length n that are accepted by both DFAs and whose
"deciding step" has even parity.

DFA representation:
- dfa_a and dfa_b are dicts with keys "states" (int), "start" (int),
  "accept" (list of int state ids), and "trans" (list of lists of ints).
- trans[state][bit] gives the next state after reading bit 0 or 1.
- A string is accepted by a DFA iff, after reading it from start, the final
  state is in accept.

For w and t of length n, define d(w, t) as the first index i in [0, n) such
that w[i] != t[i]; if there is no such index, d(w, t) = n. The parity of d is
even iff d % 2 == 0.

Return the number of strings w of length n accepted by both DFAs with even
d(w, t).

Input limits: n is between 0 and 1,000,000; each DFA has between 1 and 80
states; t is a binary string of length n. The solution must handle the largest
sizes in about a second.

Worked example:
common_prefix_parity_automaton_count(
    3,
    "010",
    {"states": 1, "start": 0, "accept": [0], "trans": [[0, 0]]},
    {"states": 1, "start": 0, "accept": [0], "trans": [[0, 0]]},
)
returns 5.
'''

ENTRY = "common_prefix_parity_automaton_count"

def brute(n, t, dfa_a, dfa_b):
    if len(t) != n:
        raise ValueError("t must have length n")
    count = 0
    for bits in itertools.product("01", repeat=n):
        w = "".join(bits)
        state_a = dfa_a["start"]
        state_b = dfa_b["start"]
        for ch in w:
            bit = 1 if ch == "1" else 0
            state_a = dfa_a["trans"][state_a][bit]
            state_b = dfa_b["trans"][state_b][bit]
        if state_a not in dfa_a["accept"] or state_b not in dfa_b["accept"]:
            continue
        d = n
        for i, (x, y) in enumerate(zip(w, t)):
            if x != y:
                d = i
                break
        if d % 2 == 0:
            count += 1
    return count

def gen_small(rng):
    accept_all = {"states": 1, "start": 0, "accept": [0], "trans": [[0, 0]]}
    reject_all = {"states": 1, "start": 0, "accept": [], "trans": [[0, 0]]}
    cases = [
        (0, "", accept_all, accept_all),
        (0, "", accept_all, reject_all),
        (1, "0", accept_all, accept_all),
        (1, "1", accept_all, accept_all),
        (2, "00", accept_all, accept_all),
        (2, "01", accept_all, accept_all),
        (3, "010", accept_all, accept_all),
        (4, "1010", accept_all, accept_all),
    ]
    for _ in range(22):
        n = rng.randint(0, 4)
        states_a = rng.randint(1, 3)
        states_b = rng.randint(1, 3)
        t = "".join(rng.choice("01") for _ in range(n))
        dfa_a = {
            "states": states_a,
            "start": rng.randrange(states_a),
            "accept": [s for s in range(states_a) if rng.random() < 0.4],
            "trans": [[rng.randrange(states_a) for _ in range(2)] for _ in range(states_a)],
        }
        dfa_b = {
            "states": states_b,
            "start": rng.randrange(states_b),
            "accept": [s for s in range(states_b) if rng.random() < 0.4],
            "trans": [[rng.randrange(states_b) for _ in range(2)] for _ in range(states_b)],
        }
        cases.append((n, t, dfa_a, dfa_b))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1_000_000
        states_a = 60
        states_b = 60
        t = "".join(rng.choice("01") for _ in range(n))
        dfa_a = {
            "states": states_a,
            "start": rng.randrange(states_a),
            "accept": [s for s in range(states_a) if rng.random() < 0.35],
            "trans": [[rng.randrange(states_a) for _ in range(2)] for _ in range(states_a)],
        }
        dfa_b = {
            "states": states_b,
            "start": rng.randrange(states_b),
            "accept": [s for s in range(states_b) if rng.random() < 0.35],
            "trans": [[rng.randrange(states_b) for _ in range(2)] for _ in range(states_b)],
        }
        cases.append((n, t, dfa_a, dfa_b))
    return cases
