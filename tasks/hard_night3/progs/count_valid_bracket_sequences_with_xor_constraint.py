import itertools

SPEC = '''
Task: count_valid_bracket_sequences_with_xor_constraint(n, target_mask)

Return the number of well-formed bracket sequences of length 2n over the alphabet {'(', ')'} such that the bit mask derived from the sequence has even xor parity relative to target_mask.

Definitions:
- A sequence is well-formed if it contains exactly n '(' and n ')', every prefix has at least as many '(' as ')', and the total counts are equal.
- Positions are 0-based.
- For i = 0, ..., n-1, let p_i be the position of the (i+1)-th '(' in the sequence.
- The mask has n bits: bit i is 1 if p_i is odd, otherwise 0. mask = sum((1 if p_i is odd else 0) << i for i in range(n)).
- parity(x) = popcount(x) mod 2.
- The sequence is accepted iff parity(mask ^ target_mask) == 0, equivalently parity(mask) == parity(target_mask).

Input limits:
- 0 <= n <= 120.
- target_mask is a nonnegative integer.
- The answer is a Python integer.
- The three largest allowed cases must be solvable in about one second total.

Worked example:
- n = 2, target_mask = 0.
- Valid sequences: "()()" gives mask 0 and "(())" gives mask 2.
- Only "()()" has parity(mask) == parity(target_mask), so the answer is 1.
'''

ENTRY = "count_valid_bracket_sequences_with_xor_constraint"

def brute(n, target_mask):
    total = 0
    for positions in itertools.combinations(range(2 * n), n):
        pos = set(positions)
        height = 0
        ok = True
        for i in range(2 * n):
            if i in pos:
                height += 1
            else:
                height -= 1
                if height < 0:
                    ok = False
                    break
        if not ok or height != 0:
            continue
        mask = 0
        for i, p in enumerate(positions):
            if p % 2 == 1:
                mask |= (1 << i)
        if (bin(mask).count('1') % 2) == (bin(target_mask).count('1') % 2):
            total += 1
    return total

def gen_small(rng):
    return [
        (0, 0), (0, 1), (0, 2), (0, 3),
        (1, 0), (1, 1), (1, 2), (1, 3),
        (2, 0), (2, 1), (2, 2), (2, 3),
        (3, 0), (3, 1), (3, 2), (3, 3), (3, 4), (3, 5), (3, 6), (3, 7),
        (4, 0), (4, 1), (4, 2), (4, 3), (4, 4), (4, 5), (4, 6), (4, 7),
        (5, 0), (5, 1), (5, 2), (5, 3),
    ]

def gen_large(rng):
    return [
        (120, 0),
        (120, 1),
        (120, (1 << 120) | 3),
    ]
