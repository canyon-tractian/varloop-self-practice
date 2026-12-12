import itertools

SPEC = '''
bitonic_permutation_profile_prefix_sum(n, threshold)

Count permutations p of [n] = {1, 2, ..., n} satisfying both rules below.

Definitions:
- Left-to-right maxima list L(p): scan p left to right; append x to L(p) exactly when x is larger than every earlier element.
- For every prefix length k = 1..n, let xor_k be the XOR of the values in L(p[:k]) (the left-to-right maxima seen so far). If no new maximum appears at position k, xor_k equals the previous xor.
- Let q be the parity sequence [v & 1 for v in L(p)]. The sequence q is bitonic when it can be written as 0^a 1^b 0^c for some nonnegative integers a, b, c with a + b + c = len(q). Thus all-zero, all-one, and rise-then-fall binary sequences are bitonic.

Rules:
1. For every k = 1..n, xor_k > threshold.
2. q is bitonic as defined above.

Return the number of permutations of [n] satisfying both rules. For n = 0, return 1.

Input limits:
- n is an integer with 0 <= n <= 16.
- threshold is an integer with 0 <= threshold <= 31.
- The largest cases have n = 16; a correct solution must handle all three largest queries in about one second.

Worked example:
bitonic_permutation_profile_prefix_sum(3, 0) == 5
'''

ENTRY = "bitonic_permutation_profile_prefix_sum"


def brute(n, threshold):
    if n == 0:
        return 1
    count = 0
    for p in itertools.permutations(range(1, n + 1)):
        maxima = []
        current = 0
        xor = 0
        ok = True
        for x in p:
            if x > current:
                current = x
                maxima.append(x)
                xor ^= x
            if xor <= threshold:
                ok = False
                break
        if not ok:
            continue
        q = [v & 1 for v in maxima]
        m = len(q)
        bitonic = False
        for a in range(m + 1):
            for b in range(m - a + 1):
                c = m - a - b
                if q == [0] * a + [1] * b + [0] * c:
                    bitonic = True
                    break
            if bitonic:
                break
        if bitonic:
            count += 1
    return count


def gen_small(rng):
    return [
        (0, 0), (0, 5),
        (1, 0), (1, 1), (1, 2), (1, 5),
        (2, 0), (2, 1), (2, 2), (2, 3),
        (3, 0), (3, 1), (3, 2), (3, 3), (3, 5),
        (4, 0), (4, 1), (4, 2), (4, 3), (4, 5),
        (5, 0), (5, 1), (5, 2), (5, 3), (5, 5),
        (6, 0), (6, 1), (6, 2), (6, 3),
    ]


def gen_large(rng):
    return [
        (16, 0),
        (16, 5),
        (16, 15),
    ]
