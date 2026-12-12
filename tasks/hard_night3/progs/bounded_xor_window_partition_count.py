import random

SPEC = '''
bounded_xor_window_partition_count(s, cutoff)

s is a circular binary string of length n (1 <= n <= 3000), consisting only of '0' and '1'.
The gaps are indexed 0..n-1; gap i is the cut between bit i and bit (i+1) mod n.
A partition is a subset C of gaps. The blocks are the maximal cyclic segments between consecutive gaps in C. If C is empty, the single block is the whole string.
The xor of a block is the parity of the number of '1' bits in it (xor of the bits).
A partition is good iff every block has parity <= cutoff.
Return the number of good subsets C, modulo 1000000007.
Input size limits: 1 <= n <= 3000, cutoff is a nonnegative integer. A correct solution must handle the largest sizes in about a second.
Worked example: bounded_xor_window_partition_count('00', 0) == 4.
'''

ENTRY = "bounded_xor_window_partition_count"

def brute(s, cutoff):
    n = len(s)
    bits = [1 if ch == '1' else 0 for ch in s]
    total = 0
    for mask in range(1 << n):
        cuts = [i for i in range(n) if ((mask >> i) & 1)]
        blocks = []
        if not cuts:
            blocks.append(bits)
        else:
            m = len(cuts)
            for idx, i in enumerate(cuts):
                j = cuts[(idx + 1) % m]
                block = []
                pos = (i + 1) % n
                while True:
                    block.append(bits[pos])
                    if pos == j:
                        break
                    pos = (pos + 1) % n
                blocks.append(block)
        ok = True
        for block in blocks:
            if (sum(block) % 2) > cutoff:
                ok = False
                break
        if ok:
            total += 1
    return total % 1000000007

def gen_small(rng):
    return [
        ('0', 0), ('0', 1), ('1', 0), ('1', 1),
        ('00', 0), ('01', 0), ('10', 0), ('11', 0),
        ('00', 1), ('01', 1), ('11', 1), ('01', 2),
        ('000', 0), ('001', 0), ('010', 0), ('011', 0),
        ('100', 0), ('101', 0), ('110', 0), ('111', 0),
        ('0000', 0), ('0011', 0), ('0101', 0), ('0110', 0),
        ('1001', 0), ('1010', 0), ('1111', 0), ('0000', 1),
        ('0101', 1), ('1111', 1), ('0011', 1), ('111', 5),
    ]

def gen_large(rng):
    return [
        ('0' * 3000, 0),
        ('1' * 3000, 0),
        ('01' * 1500, 2),
    ]
