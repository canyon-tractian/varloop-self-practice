SPEC = '''
karatsuba_like_integer_prefix_product_mod_prime(prefixes, p)

Given a list of decimal strings `prefixes` and a prime `p`, compute the sum of products of pairwise digit-wise prefix hash values modulo `p`.

Definitions:
- Each string in `prefixes` is a nonempty decimal integer literal. It contains only digits '0'-'9'. It has no leading zero unless the whole string is "0".
- Let s = s_0 s_1 ... s_{m-1}, where m = len(s). The digit-wise prefix hash of s is:
  h(s) = (sum_{i=0}^{m-1} int(s_i) * (i + 1)) mod p.
- The answer is:
  sum_{0 <= i < j < len(prefixes)} (h(prefixes[i]) * h(prefixes[j])) mod p.
- Return one integer in the range [0, p - 1].

Rules:
- `p` is always a prime.
- Duplicate prefixes are counted with multiplicity.
- The empty list and a one-element list return 0.
- Input size limits: len(prefixes) <= 50000, each prefix has length at most 100, and the total number of digits across all prefixes is at most 3000000. The solution must handle the largest allowed inputs in about one second.

Worked example:
prefixes = ["12", "3", "45"], p = 1000000007.
h("12") = 1*1 + 2*2 = 5 mod p.
h("3") = 3*1 = 3 mod p.
h("45") = 4*1 + 5*2 = 14 mod p.
Answer = (5*3 + 5*14 + 3*14) mod p = (15 + 70 + 42) mod p = 127.
'''

ENTRY = "karatsuba_like_integer_prefix_product_mod_prime"

def brute(prefixes, p):
    def h(s):
        return sum(int(ch) * (i + 1) for i, ch in enumerate(s)) % p

    hs = [h(s) for s in prefixes]
    total = 0
    for i in range(len(hs)):
        for j in range(i + 1, len(hs)):
            total = (total + hs[i] * hs[j]) % p
    return total

def gen_small(rng):
    small_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
                    53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
    tuples = [
        ([], 7),
        (["0"], 7),
        (["5"], 2),
        (["0", "0"], 5),
        (["1", "2"], 3),
        (["12", "3", "45"], 1000000007),
        (["9", "9", "9"], 11),
        (["10", "20", "30"], 7),
        (["123", "456", "789"], 13),
        (["7", "7", "7", "7"], 97),
        (["1", "1", "2", "3", "5"], 31),
        (["100", "200", "300", "400"], 97),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 5)
        prefixes = []
        for _ in range(n):
            if rng.random() < 0.1:
                prefixes.append("0")
                continue
            length = rng.randint(1, 4)
            first = str(rng.randint(1, 9))
            rest = "".join(str(rng.randint(0, 9)) for _ in range(length - 1))
            prefixes.append(first + rest)
        tuples.append((prefixes, rng.choice(small_primes)))
    return tuples

def gen_large(rng):
    p = 1000000007
    tuples = []
    for _ in range(3):
        prefixes = []
        for _ in range(50000):
            first = str(rng.randint(1, 9))
            rest = "".join(str(rng.randint(0, 9)) for _ in range(59))
            prefixes.append(first + rest)
        tuples.append((prefixes, p))
    return tuples
