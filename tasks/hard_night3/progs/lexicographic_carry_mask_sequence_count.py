import itertools

SPEC = '''
lexicographic_carry_mask_sequence_count(n, start, transitions, L, bound, accepts)

Count strings s of length k, where 1 <= k <= L, over the decimal digits 0-9, such that:
1. s is accepted by a deterministic digit automaton: reading s left-to-right from state start, each digit d moves to transitions[state][d]; s is accepted iff the final state is in accepts.
2. The carry mask of s is lexicographically below bound.

Definitions:
- Let the digits of s, from least significant to most significant, be d_0, d_1, ..., d_{k-1}.
- carry_in_0 = 0. For i = 0, ..., k-1:
  carry_out_i = 1 if 2*d_i + carry_in_i >= 10 else 0,
  carry_in_{i+1} = carry_out_i.
- The carry mask M(s) is the binary string bit_k bit_{k-1} ... bit_0, where bit_0 = 0 and bit_{i+1} = carry_out_i for i = 0, ..., k-1. Thus M(s) has length k+1.
- Lexicographic comparison of binary strings compares characters left to right. If one string is a prefix of the other, the shorter string is smaller.

Return the number of accepted strings s of length 1 through L whose carry mask is lexicographically below bound. The answer may exceed 2^63; return a Python integer.

Input limits:
- 1 <= n <= 6.
- 0 <= start < n.
- transitions is an n by 10 list of integers in [0, n-1].
- 1 <= L <= 10^9.
- bound is a binary string of length 1 to 8.
- accepts is a list of distinct states in [0, n-1].

The solution must handle the largest sizes in about a second.

Worked example:
lexicographic_carry_mask_sequence_count(
    2, 0,
    [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
     [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]],
    1, "1", [0]
)
returns 5.
'''

ENTRY = "lexicographic_carry_mask_sequence_count"

def brute(n, start, transitions, L, bound, accepts):
    total = 0
    for k in range(1, L + 1):
        for digits in itertools.product(range(10), repeat=k):
            state = start
            for d in digits:
                state = transitions[state][d]
            if state not in accepts:
                continue

            carry_in = 0
            carry_outs = []
            for j in range(k - 1, -1, -1):
                d = digits[j]
                carry_out = 1 if 2 * d + carry_in >= 10 else 0
                carry_outs.append(carry_out)
                carry_in = carry_out

            bits = ['0'] * (k + 1)
            for i in range(k):
                bits[i + 1] = str(carry_outs[i])
            mask = ''.join(bits[i] for i in range(k, -1, -1))

            i = 0
            less = False
            equal = True
            while i < min(len(mask), len(bound)):
                if mask[i] != bound[i]:
                    equal = False
                    less = mask[i] < bound[i]
                    break
                i += 1
            if equal:
                less = len(mask) < len(bound)

            if less:
                total += 1
    return total

def gen_small(rng):
    tuples = [
        (1, 0, [[0] * 10], 1, '0', [0]),
        (1, 0, [[0] * 10], 1, '1', [0]),
        (1, 0, [[0] * 10], 1, '00', [0]),
        (1, 0, [[0] * 10], 1, '01', [0]),
        (1, 0, [[0] * 10], 2, '0', [0]),
        (1, 0, [[0] * 10], 2, '10', [0]),
        (2, 0, [[0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
                [1, 0, 1, 0, 1, 0, 1, 0, 1, 0]], 2, '1', [0, 1]),
        (2, 1, [[1] * 10, [0] * 10], 2, '00', []),
        (3, 2, [[0, 1, 2, 0, 1, 2, 0, 1, 2, 0],
                [1, 2, 0, 1, 2, 0, 1, 2, 0, 1],
                [2, 0, 1, 2, 0, 1, 2, 0, 1, 2]], 3, '11', [2]),
        (1, 0, [[0] * 10], 3, '000', [0]),
    ]
    while len(tuples) < 25:
        n = rng.randint(1, 3)
        start = rng.randrange(n)
        transitions = [[rng.randrange(n) for _ in range(10)] for _ in range(n)]
        L = rng.randint(1, 3)
        bound = ''.join(rng.choice('01') for _ in range(rng.randint(1, 3)))
        accepts = [i for i in range(n) if rng.random() < 0.5]
        tuples.append((n, start, transitions, L, bound, accepts))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 6
        start = rng.randrange(n)
        transitions = [[rng.randrange(n) for _ in range(10)] for _ in range(n)]
        L = 10 ** 9
        bound = ''.join(rng.choice('01') for _ in range(rng.randint(2, 5)))
        accepts = [rng.randrange(n)]
        tuples.append((n, start, transitions, L, bound, accepts))
    return tuples
