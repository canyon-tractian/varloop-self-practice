import math
import itertools
import random

SPEC = '''
count_words_with_lcm_stack_xor_prefix(n, k, max_height, target_lcm, target_xor)

Count strings s_1 ... s_n over the alphabet {0, 1, ..., k-1} satisfying all of the following.

Let v_i = s_i + 1. Simulate a stack, initially empty, from left to right:
- If v_i is even, push v_i onto the stack. The simulation is invalid if this would make the stack height greater than max_height.
- If v_i is odd, pop one element from the stack. The simulation is invalid if the stack is empty.

Let L be the least common multiple of all values that were pushed during the simulation. If nothing was pushed, L = 1. Require L == target_lcm.

Let p_0 = 0 and p_i = p_{i-1} xor s_i for i = 1..n. Let y = xor_{i=1..n} p_i. Require y == target_xor.

Return the number of valid strings.

Limits: 0 <= n <= 100000, 2 <= k <= 4, 0 <= max_height <= 3, 1 <= target_lcm <= 12, 0 <= target_xor <= 3. A correct solution must handle the largest sizes in about a second.

Worked example: count_words_with_lcm_stack_xor_prefix(1, 2, 1, 2, 1) == 1.
The only valid string is (1,): v_1 = 2 is pushed, L = 2, p_1 = 1, y = 1.
'''

ENTRY = "count_words_with_lcm_stack_xor_prefix"

def brute(n, k, max_height, target_lcm, target_xor):
    total = 0
    for s in itertools.product(range(k), repeat=n):
        stack = []
        pushed = []
        p = 0
        y = 0
        ok = True
        for x in s:
            v = x + 1
            if v % 2 == 0:
                if len(stack) + 1 > max_height:
                    ok = False
                    break
                stack.append(v)
                pushed.append(v)
            else:
                if not stack:
                    ok = False
                    break
                stack.pop()
            p ^= x
            y ^= p
        if not ok:
            continue
        lcm_value = 1
        for v in pushed:
            lcm_value = math.lcm(lcm_value, v)
        if lcm_value == target_lcm and y == target_xor:
            total += 1
    return total

def gen_small(rng):
    cases = [
        (0, 2, 0, 1, 0),
        (0, 2, 3, 1, 0),
        (0, 3, 2, 6, 3),
        (1, 2, 0, 1, 0),
        (1, 2, 1, 2, 1),
        (1, 2, 1, 1, 0),
        (1, 3, 1, 2, 2),
        (1, 3, 1, 3, 1),
        (2, 2, 0, 1, 0),
        (2, 2, 1, 2, 1),
        (2, 2, 2, 2, 0),
        (2, 3, 1, 6, 1),
        (2, 3, 2, 2, 3),
        (3, 2, 1, 2, 1),
        (3, 2, 2, 2, 0),
        (3, 3, 1, 6, 2),
        (3, 3, 2, 2, 0),
        (4, 2, 2, 2, 1),
        (4, 3, 2, 6, 3),
        (4, 3, 3, 2, 1),
        (2, 3, 0, 1, 0),
        (3, 3, 0, 1, 0),
        (4, 3, 0, 1, 0),
        (2, 2, 3, 2, 1),
        (3, 2, 3, 2, 0),
        (4, 2, 3, 2, 1),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 4)
        k = rng.randint(2, 3)
        max_height = rng.randint(0, 2)
        target_lcm = rng.choice([1, 2, 3, 6])
        target_xor = rng.randint(0, 3)
        cases.append((n, k, max_height, target_lcm, target_xor))
    return cases[:30]

def gen_large(rng):
    return [
        (100000, 2, 3, 2, 1),
        (100000, 3, 2, 2, 2),
        (100000, 4, 2, 4, 3),
    ]
