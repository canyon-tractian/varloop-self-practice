SPEC = '''
digit_carry_automaton_count_bounded_length(B, limit, max_length, carry_limit, start_state, final_states, forbidden_states, transitions)

Count the positive integers n such that:
1. n <= limit.
2. The base-B representation of n has length at most max_length. Representations have no leading zeros.
3. Processing the digits of n from most significant to least significant through the deterministic automaton given by transitions starts in start_state with carry 0. For each digit d, transitions[state][d] is a tuple (next_state, next_carry). If next_state is in forbidden_states or next_carry > carry_limit, the number is rejected. Otherwise the automaton moves to next_state with carry next_carry. The initial state is also checked: if start_state is in forbidden_states, the count is 0.
4. After all digits are processed, the number is accepted exactly when the current state is in final_states and the current carry is at most carry_limit.

Return the number of accepted integers as an int.

Input limits: 2 <= B <= 10; 0 <= limit <= 10**18 - 1; 1 <= max_length <= 18; state_count = len(transitions) is between 1 and 4; 0 <= carry_limit <= 2; 0 <= start_state < state_count; final_states and forbidden_states are subsets of range(state_count); transitions has state_count entries, each entry has B entries, and each entry is a tuple (next_state, next_carry) with 0 <= next_state < state_count and 0 <= next_carry <= B - 1. The solution must handle the largest sizes in about a second.

Worked example:
digit_carry_automaton_count_bounded_length(2, 5, 3, 1, 0, [1], [], [[(0, 0), (1, 1)], [(1, 0), (0, 1)]]) == 3
The accepted numbers are 1, 2, and 4.
'''

ENTRY = "digit_carry_automaton_count_bounded_length"

def brute(B, limit, max_length, carry_limit, start_state, final_states, forbidden_states, transitions):
    state_count = len(transitions)
    final_set = set(final_states)
    forbidden_set = set(forbidden_states)
    if start_state in forbidden_set:
        return 0
    count = 0
    for n in range(1, limit + 1):
        digits = []
        x = n
        while x:
            digits.append(x % B)
            x //= B
        digits.reverse()
        if len(digits) > max_length:
            continue
        state = start_state
        carry = 0
        ok = True
        for d in digits:
            next_state, next_carry = transitions[state][d]
            if next_state in forbidden_set or next_carry > carry_limit:
                ok = False
                break
            state = next_state
            carry = next_carry
        if ok and state in final_set and carry <= carry_limit:
            count += 1
    return count

def gen_small(rng):
    tuples = []
    tuples.append((2, 0, 1, 0, 0, [0], [], [[(0, 0), (0, 0)]]))
    tuples.append((2, 1, 1, 0, 0, [0], [], [[(0, 0), (0, 0)]]))
    tuples.append((2, 1, 1, 0, 0, [1], [], [[(0, 0), (0, 0)]]))
    tuples.append((2, 5, 3, 1, 0, [1], [], [[(0, 0), (1, 1)], [(1, 0), (0, 1)]]))
    tuples.append((2, 7, 2, 1, 0, [1], [], [[(0, 0), (1, 1)], [(1, 0), (0, 1)]]))
    tuples.append((2, 3, 3, 1, 0, [], [], [[(0, 0), (1, 1)], [(1, 0), (0, 1)]]))
    tuples.append((2, 3, 3, 1, 0, [1], [0], [[(0, 0), (1, 1)], [(1, 0), (0, 1)]]))
    tuples.append((2, 3, 3, 1, 0, [1], [1], [[(0, 0), (1, 1)], [(1, 0), (0, 1)]]))
    tuples.append((3, 20, 3, 0, 0, [0], [], [[(0, 0), (0, 0), (0, 0)]]))
    tuples.append((2, 4, 1, 1, 0, [0], [], [[(0, 0), (0, 1)]]))
    tuples.append((2, 4, 1, 0, 0, [0], [], [[(0, 0), (0, 1)]]))
    tuples.append((10, 99, 2, 2, 0, [9], [], [[(9, 2) for d in range(10)]]))
    tuples.append((2, 5, 3, 1, 0, [1], [], [[(0, 0), (1, 2)], [(1, 0), (0, 1)]]))
    for _ in range(30):
        B = rng.choice([2, 3, 4, 5])
        state_count = rng.randint(1, 3)
        carry_limit = rng.randint(0, 2)
        start_state = rng.randrange(state_count)
        final_states = [s for s in range(state_count) if rng.random() < 0.5]
        forbidden_states = [s for s in range(state_count) if rng.random() < 0.3]
        transitions = [
            [(rng.randrange(state_count), rng.randint(0, B - 1)) for d in range(B)]
            for s in range(state_count)
        ]
        limit = rng.randint(0, 40)
        max_length = rng.randint(1, 4)
        tuples.append((B, limit, max_length, carry_limit, start_state, final_states, forbidden_states, transitions))
    return tuples

def gen_large(rng):
    B = 10
    state_count = 4
    carry_limit = 2
    start_state = 0
    final_states = [1, 3]
    forbidden_states = [2]
    limit = 10 ** 18 - 1
    max_length = 18
    result = []
    for _ in range(3):
        transitions = [
            [(rng.randrange(state_count), rng.randint(0, carry_limit)) for d in range(B)]
            for s in range(state_count)
        ]
        result.append((B, limit, max_length, carry_limit, start_state, final_states, forbidden_states, transitions))
    return result
