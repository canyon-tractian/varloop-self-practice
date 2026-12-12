SPEC = '''Given a binary string s, an integer k, and a nonnegative integer mask m, return how many prefixes have xor-weight at most k relative to m.

For each prefix length i from 0 to len(s), let p_i be the integer whose binary representation is s[:i] (p_0 = 0). Let w_i be the number of 1-bits in the binary representation of p_i XOR m, where p_i is zero-extended to the bit length of m. Return the count of i in [0, len(s)] such that w_i <= k.

Input limits: 0 <= len(s) <= 200000; 0 <= k <= len(s); 0 <= m <= 2**64 - 1. The solution must handle the largest sizes in about a second.

Worked example: balanced_prefix_xor_candidate_count("101", 1, 3) returns 2. The prefix weights are w_0 = 2, w_1 = 1, w_2 = 1, w_3 = 2, so two prefixes satisfy w_i <= 1.'''

ENTRY = "balanced_prefix_xor_candidate_count"

def brute(s, k, m):
    count = 0
    for i in range(len(s) + 1):
        p = int(s[:i], 2) if i else 0
        if (p ^ m).bit_count() <= k:
            count += 1
    return count

def gen_small(rng):
    tuples = [
        ("", 0, 0),
        ("", 0, 7),
        ("0", 0, 0),
        ("0", 0, 1),
        ("0", 1, 1),
        ("1", 0, 0),
        ("1", 0, 1),
        ("1", 1, 1),
        ("1", 1, 0),
        ("01", 0, 0),
        ("01", 1, 1),
        ("01", 2, 3),
        ("10", 1, 2),
        ("11", 0, 3),
        ("11", 1, 3),
        ("101", 1, 3),
        ("101", 2, 3),
        ("110", 1, 5),
        ("111", 2, 7),
        ("000", 0, 0),
        ("000", 1, 1),
        ("111", 3, 0),
        ("0101", 2, 5),
        ("1010", 2, 10),
        ("0011", 1, 3),
        ("1000", 1, 8),
        ("0110", 2, 6),
        ("1001", 1, 9),
        ("0101", 3, 15),
        ("1100", 2, 12),
        ("1010", 4, 0),
    ]
    for _ in range(10):
        n = rng.randint(0, 5)
        s = "".join(rng.choice("01") for _ in range(n))
        k = rng.randint(0, n)
        m = rng.randint(0, 15)
        tuples.append((s, k, m))
    return tuples

def gen_large(rng):
    s1 = "".join(rng.choice("01") for _ in range(200000))
    s2 = "".join(rng.choice("01") for _ in range(200000))
    s3 = "".join(rng.choice("01") for _ in range(200000))
    return [
        (s1, 100000, rng.getrandbits(64)),
        (s2, 0, rng.getrandbits(64)),
        (s3, 200000, rng.getrandbits(64)),
    ]
