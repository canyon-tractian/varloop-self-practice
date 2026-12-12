import math
import itertools

SPEC = '''
lattice_gcd_triple_count_under_limit(N, k)

Count triples (a, b, c) of positive integers with 1 <= a, b, c <= N such that:
1. a, b, c are pairwise coprime: gcd(a, b) == gcd(a, c) == gcd(b, c) == 1.
2. The xor-prefix condition holds: the binary xor s = a xor b xor c has at most k set bits.

Return the number of such triples as an int.

Input limits: N is an integer from 1 to 3000, and k is either 0 or 1.
The solution must handle the largest sizes in about one second.

Worked example:
lattice_gcd_triple_count_under_limit(3, 0) == 6
The six triples are the permutations of (1, 2, 3).
'''

ENTRY = "lattice_gcd_triple_count_under_limit"

def brute(N, k):
    count = 0
    for a in range(1, N + 1):
        for b in range(1, N + 1):
            for c in range(1, N + 1):
                if math.gcd(a, b) != 1 or math.gcd(a, c) != 1 or math.gcd(b, c) != 1:
                    continue
                if bin(a ^ b ^ c).count("1") > k:
                    continue
                count += 1
    return count

def gen_small(rng):
    tuples = list(itertools.product(range(1, 8), [0, 1]))
    while len(tuples) < 25:
        tuples.append((rng.randint(1, 7), rng.choice([0, 1])))
    return tuples

def gen_large(rng):
    return [(3000, 0), (3000, 1), (2500, 1)]
