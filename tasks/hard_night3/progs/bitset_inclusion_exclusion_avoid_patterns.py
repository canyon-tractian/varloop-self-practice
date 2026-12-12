SPEC = '''
bitset_inclusion_exclusion_avoid_patterns(B, patterns)

Count binary strings of length at most B, inclusive of the empty string, that avoid every forbidden substring pattern.

Signature:
    bitset_inclusion_exclusion_avoid_patterns(B, patterns)

Arguments:
    B: integer, 0 <= B <= 1000.
    patterns: list of distinct binary strings, each of length 1 through 4. The empty pattern is not allowed.

Return value:
    int: exact number of binary strings s such that 0 <= len(s) <= B and no pattern in patterns occurs as a substring of s.

Rules:
    - The empty string is counted when B >= 0.
    - A pattern longer than a candidate string cannot occur in that string.
    - Duplicate patterns are not allowed in the input.
    - The solution must handle the largest allowed inputs in about one second.
    - Do not return a modulo value.

Worked example:
    B = 3
    patterns = ["11"]
    return 11

    Counts by length: length 0: 1, length 1: 2, length 2: 3, length 3: 5.
'''

ENTRY = "bitset_inclusion_exclusion_avoid_patterns"

def brute(B, patterns):
    total = 0
    for n in range(0, B + 1):
        for mask in range(1 << n):
            s = format(mask, '0{}b'.format(n)) if n else ''
            if all(p not in s for p in patterns):
                total += 1
    return total

def gen_small(rng):
    all_pats = [
        '0', '1',
        '00', '01', '10', '11',
        '000', '001', '010', '011', '100', '101', '110', '111'
    ]
    tuples = [
        (0, []),
        (0, ['0']),
        (1, []),
        (1, ['0']),
        (1, ['1']),
        (2, ['11']),
        (2, ['00', '11']),
        (3, ['11']),
        (3, ['01', '10']),
        (4, ['000']),
        (5, ['010', '101']),
        (6, ['111', '000']),
        (2, ['0', '1']),
        (3, ['00', '11', '010']),
        (4, ['001', '110']),
        (5, ['111', '000', '010']),
    ]
    for _ in range(24):
        B = rng.randint(0, 6)
        k = rng.randint(0, 3)
        pats = rng.sample(all_pats, k)
        tuples.append((B, pats))
    return tuples

def gen_large(rng):
    return [
        (1000, ['111', '000', '101']),
        (1000, ['0011', '1100', '0101', '1010']),
        (1000, ['0000', '1111', '0010', '0100', '1000', '0001']),
    ]
