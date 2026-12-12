import random
import itertools

SPEC = '''
dynamic_suffix_automaton_lex_min_string(alphabet, transitions, start, accepts, operations, max_len)

You are given a complete deterministic finite automaton (DFA) and a dynamic string built by operations.

Arguments:
- alphabet: list of distinct characters, used as the DFA alphabet. Lexicographic order is ordinary Python string order.
- transitions: dict mapping state id (int) to dict mapping character to state id (int). Every state has an entry for every alphabet character.
- start: int state id.
- accepts: list of int state ids that are accepting.
- operations: list of tuples. Each tuple is either ('append', ch) where ch is in alphabet, or ('reset',).
- max_len: nonnegative int.

After each operation, maintain the current string. Return a list of the same length as operations. For each operation, return the lexicographically smallest nonempty string w such that:
- len(w) <= max_len,
- w is a suffix of the current string, and
- w is accepted by the DFA from start.

If no such w exists, return None for that operation.

Lexicographic order is ordinary Python string comparison: compare characters by code point; a string that is a prefix of another is smaller.

Limits:
- len(operations) <= 20000
- |alphabet| <= 3
- number of DFA states <= 5
- max_len <= 30
- current string length <= 20000
- A correct solution must handle the largest cases in about one second.

Worked example:
alphabet = ['a', 'b']
transitions = {0: {'a': 1, 'b': 0}, 1: {'a': 0, 'b': 1}}
start = 0
accepts = [1]
operations = [('append', 'b'), ('append', 'a'), ('append', 'b'), ('reset',), ('append', 'a')]
max_len = 2

After the operations, the answers are:
[None, 'a', 'ab', None, 'a']
'''

ENTRY = "dynamic_suffix_automaton_lex_min_string"


def brute(alphabet, transitions, start, accepts, operations, max_len):
    accept_set = set(accepts)

    def dfa_accepts(w):
        state = start
        for ch in w:
            state = transitions[state][ch]
        return state in accept_set

    answers = []
    s = ""
    for op in operations:
        if op[0] == "append":
            s += op[1]
        elif op[0] == "reset":
            s = ""
        else:
            raise ValueError("unknown operation")

        best = None
        for length in range(1, min(max_len, len(s)) + 1):
            for w in itertools.product(alphabet, repeat=length):
                w = "".join(w)
                if s.endswith(w) and dfa_accepts(w):
                    if best is None or w < best:
                        best = w
        answers.append(best)
    return answers


def gen_small(rng):
    transitions = {0: {"a": 1, "b": 0}, 1: {"a": 0, "b": 1}}
    alphabet = ["a", "b"]
    cases = [
        (alphabet, transitions, 0, [1], [], 5),
        (alphabet, transitions, 0, [1], [("reset",)], 3),
        (alphabet, transitions, 0, [1], [("append", "a")], 0),
        (alphabet, transitions, 0, [1], [("append", "a")], 1),
        (alphabet, transitions, 0, [1], [("append", "b")], 2),
        (alphabet, transitions, 0, [1], [("append", "a")], 10),
        (alphabet, transitions, 0, [1], [("append", "b")], 5),
        (alphabet, transitions, 0, [1], [("append", "a"), ("append", "b")], 2),
        (alphabet, transitions, 0, [1], [("append", "b"), ("append", "a")], 2),
        (alphabet, transitions, 0, [1], [("append", "a"), ("append", "b")], 1),
        (alphabet, transitions, 0, [1], [("append", "a")], 1),
        (alphabet, transitions, 0, [1], [("append", "b"), ("append", "a"), ("append", "b")], 2),
    ]
    for _ in range(15):
        ops = []
        for _ in range(rng.randint(0, 6)):
            if rng.random() < 0.2:
                ops.append(("reset",))
            else:
                ops.append(("append", rng.choice(alphabet)))
        cases.append((alphabet, transitions, 0, [1], ops, rng.randint(0, 3)))
    return cases


def gen_large(rng):
    alphabet = ["a", "b"]
    transitions = {0: {"a": 1, "b": 0}, 1: {"a": 0, "b": 1}}
    cases = []
    for _ in range(3):
        ops = []
        for _ in range(20000):
            if rng.random() < 0.05:
                ops.append(("reset",))
            else:
                ops.append(("append", rng.choice(alphabet)))
        cases.append((alphabet, transitions, 0, [1], ops, 30))
    return cases
