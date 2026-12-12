SPEC = '''
binary_automaton_carry_limit_paths(n, k)

Count binary strings of length n over {0, 1} that are accepted by the following automaton while keeping the carry count at most k.

Automaton:
- States: 0 = no pending carry, 1 = pending carry.
- Start state: 0. Start carry count: 0.
- Transitions on input bit b:
  - State 0, b=0: stay in state 0, carry count unchanged.
  - State 0, b=1: move to state 1, carry count += 1.
  - State 1, b=0: move to state 0, carry count unchanged.
  - State 1, b=1: stay in state 1, carry count += 1.
- Accept iff the final state is 0 and the final carry count is <= k.

Return the number of accepted binary strings as an int.

Input limits: 0 <= n <= 5000, 0 <= k <= 50. The solution must handle the largest sizes in about one second.

Worked example: binary_automaton_carry_limit_paths(3, 1) == 3, because the accepted strings are "000", "010", and "100".
'''

ENTRY = "binary_automaton_carry_limit_paths"

def brute(n, k):
    count = 0
    for bits in itertools.product("01", repeat=n):
        state = 0
        carry = 0
        for b in bits:
            if state == 0:
                if b == "0":
                    pass
                else:
                    state = 1
                    carry += 1
            else:
                if b == "0":
                    state = 0
                else:
                    carry += 1
        if state == 0 and carry <= k:
            count += 1
    return count

def gen_small(rng):
    return [
        (0, 0), (0, 5), (1, 0), (1, 1), (2, 0), (2, 1), (2, 2),
        (3, 0), (3, 1), (3, 2), (4, 0), (4, 1), (4, 2), (4, 3),
        (5, 0), (5, 1), (5, 2), (5, 3), (6, 1), (6, 2), (6, 4),
        (7, 2), (7, 3), (8, 0), (8, 4), (8, 8), (9, 3), (10, 5),
        (2, 5), (6, 6),
    ]

def gen_large(rng):
    return [
        (5000, 0),
        (5000, 25),
        (3000, 50),
    ]
