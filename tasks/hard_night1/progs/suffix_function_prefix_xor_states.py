SPEC = '''
suffix_function_prefix_xor_states(s, patterns, targets)

You are given a binary string s of length n, a list of m nonempty binary patterns, and a list of m binary targets.

Define the prefix parity array P of length n + 1 by:
- P[0] = 0
- P[i] = P[i - 1] XOR int(s[i - 1]) for 1 <= i <= n

For a pattern p of length k and a start index i with 0 <= i <= n - k, define:
- window_xor(i, k) = P[i] XOR P[i + 1] XOR ... XOR P[i + k]

Count, for each pattern p and target t, the number of start indices i such that:
- s[i:i + k] == p
- window_xor(i, k) == t

Return a list of m integers, one count per pattern, in the same order as patterns.

Rules:
- s consists only of '0' and '1'.
- Each pattern is nonempty and consists only of '0' and '1'.
- targets has the same length as patterns and contains only 0 and 1.
- Positions are 0-based.
- The return value is a plain Python list of ints.

Limits:
- 0 <= n <= 200000
- 0 <= m <= 300
- each pattern length is between 1 and 30
- the sum of pattern lengths is at most 9000
- targets are 0 or 1
- the solution must handle the largest sizes in about a second

Worked example:
s = '0101'
patterns = ['01', '10']
targets = [1, 0]
P = [0, 0, 1, 1, 0]
For '01', matching starts are i = 0 with window_xor = 1 and i = 2 with window_xor = 0, so target 1 gives 1.
For '10', matching start is i = 1 with window_xor = 0, so target 0 gives 1.
Return [1, 1].
'''

ENTRY = "suffix_function_prefix_xor_states"

def brute(s, patterns, targets):
    P = [0] * (len(s) + 1)
    for i in range(len(s)):
        P[i + 1] = P[i] ^ int(s[i])
    counts = []
    for p, t in zip(patterns, targets):
        k = len(p)
        count = 0
        for i in range(0, len(s) - k + 1):
            if s[i:i + k] != p:
                continue
            x = 0
            for j in range(i, i + k + 1):
                x ^= P[j]
            if x == t:
                count += 1
        counts.append(count)
    return counts

def gen_small(rng):
    return [
        ('', ['0'], [0]),
        ('', ['1'], [1]),
        ('0', ['0'], [0]),
        ('0', ['0'], [1]),
        ('1', ['1'], [1]),
        ('1', ['1'], [0]),
        ('01', ['01'], [0]),
        ('01', ['01'], [1]),
        ('10', ['10'], [0]),
        ('10', ['10'], [1]),
        ('0101', ['01', '10'], [1, 0]),
        ('0101', ['01', '10'], [0, 1]),
        ('0011', ['00', '11'], [0, 0]),
        ('0011', ['00', '11'], [1, 1]),
        ('1010', ['10', '01'], [0, 1]),
        ('1111', ['11'], [0]),
        ('1111', ['11'], [1]),
        ('0000', ['00'], [0]),
        ('0000', ['00'], [1]),
        ('010', ['01', '10', '0'], [1, 0, 0]),
        ('101', ['10', '01', '1'], [0, 0, 1]),
        ('001', ['00', '01', '0'], [0, 1, 0]),
        ('110', ['11', '10', '1'], [1, 0, 1]),
        ('0110', ['01', '11', '10'], [1, 0, 1]),
        ('1001', ['10', '00', '01'], [0, 0, 1]),
        ('0100', ['01', '10', '00'], [1, 0, 0]),
        ('0010', ['00', '01', '10'], [0, 1, 0]),
        ('1101', ['11', '10', '01'], [1, 0, 0]),
        ('1011', ['10', '01', '11'], [0, 0, 1]),
        ('0111', ['01', '11', '11'], [1, 1, 0]),
    ]

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 200000
        s = ''.join('1' if rng.randint(0, 1) else '0' for _ in range(n))
        m = 300
        patterns = []
        for _ in range(m):
            k = rng.randint(1, 30)
            patterns.append(''.join('1' if rng.randint(0, 1) else '0' for _ in range(k)))
        targets = [rng.randint(0, 1) for _ in range(m)]
        out.append((s, patterns, targets))
    return out
