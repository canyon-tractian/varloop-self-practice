SPEC = """
deterministic_digit_automaton_count_le_limit(limit, states, start, accepting, transitions)

Count the positive integers n with 1 <= n <= int(limit) whose decimal representation is accepted by a deterministic complete digit automaton.

Arguments:
- limit: a string of decimal digits with no leading zeros, length 1 to 18.
- states: a list of unique state-id strings, length 1 to 64.
- start: a state id from states.
- accepting: a list of state ids from states; it may be empty.
- transitions: a dict whose keys are exactly the states. Each value is a dict whose keys are exactly "0" through "9", and whose values are state ids from states.

Semantics:
- The decimal representation of a positive integer has no leading zeros.
- The automaton reads the digits left to right.
- The initial state is start.
- After reading digit d in state s, the next state is transitions[s][d].
- The integer is accepted iff the state after reading all its digits is in accepting.
- Return the number of accepted integers, as a Python int.

Input size limits:
- The largest limits have 18 decimal digits.
- The largest automata have 64 states.
- A correct solution must handle the largest cases in about a second.

Worked example:
limit = "25"
states = ["s", "t"]
start = "s"
accepting = ["t"]
transitions = {
    "s": {"0": "s", "1": "t", "2": "s", "3": "s", "4": "s", "5": "s", "6": "s", "7": "s", "8": "s", "9": "s"},
    "t": {"0": "t", "1": "t", "2": "t", "3": "t", "4": "t", "5": "t", "6": "t", "7": "t", "8": "t", "9": "t"}
}
Return 12.
"""

ENTRY = "deterministic_digit_automaton_count_le_limit"

def brute(limit, states, start, accepting, transitions):
    n = int(limit)
    accepting_set = set(accepting)
    count = 0
    for x in range(1, n + 1):
        state = start
        for ch in str(x):
            state = transitions[state][ch]
        if state in accepting_set:
            count += 1
    return count

def gen_small(rng):
    cases = [
        ("1", ["s"], "s", ["s"], {"s": {d: "s" for d in "0123456789"}}),
        ("9", ["s"], "s", [], {"s": {d: "s" for d in "0123456789"}}),
        ("10", ["s", "t"], "s", ["t"], {
            "s": {"0": "s", "1": "t", "2": "s", "3": "s", "4": "s", "5": "s", "6": "s", "7": "s", "8": "s", "9": "s"},
            "t": {d: "t" for d in "0123456789"}
        }),
        ("99", ["s", "t"], "s", ["t"], {
            "s": {"0": "s", "1": "t", "2": "s", "3": "s", "4": "s", "5": "s", "6": "s", "7": "s", "8": "s", "9": "s"},
            "t": {d: "t" for d in "0123456789"}
        }),
        ("100", ["s", "t"], "s", ["t"], {
            "s": {"0": "s", "1": "t", "2": "s", "3": "s", "4": "s", "5": "s", "6": "s", "7": "s", "8": "s", "9": "s"},
            "t": {d: "t" for d in "0123456789"}
        }),
        ("123", ["s"], "s", ["s"], {"s": {d: "s" for d in "0123456789"}}),
        ("50", ["s", "t"], "t", ["s"], {
            "s": {d: "t" for d in "0123456789"},
            "t": {d: "s" for d in "0123456789"}
        }),
        ("7", ["s", "t"], "s", ["t"], {
            "s": {d: "s" for d in "0123456789"},
            "t": {d: "t" for d in "0123456789"}
        }),
        ("20", ["s", "t"], "s", ["s", "t"], {
            "s": {d: "t" for d in "0123456789"},
            "t": {d: "s" for d in "0123456789"}
        }),
        ("1000", ["s"], "s", ["s"], {"s": {d: "s" for d in "0123456789"}})
    ]
    for _ in range(24):
        n_states = rng.randint(1, 3)
        states = ["s%d" % i for i in range(n_states)]
        start = rng.choice(states)
        accepting = [s for s in states if rng.random() < 0.4]
        transitions = {s: {d: rng.choice(states) for d in "0123456789"} for s in states}
        limit = str(rng.randint(1, 80))
        cases.append((limit, states, start, accepting, transitions))
    return cases

def gen_large(rng):
    cases = []
    limits = [
        "100000000000000000",
        "999999999999999999",
        str(rng.randint(10 ** 17, 10 ** 18 - 1))
    ]
    for limit in limits:
        states = ["q%d" % i for i in range(64)]
        start = states[0]
        accepting = [states[i] for i in range(0, 64, 9)]
        transitions = {s: {d: rng.choice(states) for d in "0123456789"} for s in states}
        cases.append((limit, states, start, accepting, transitions))
    return cases
