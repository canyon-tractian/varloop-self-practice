import random

SPEC = '''
binary_trie_lex_bound_count_with_prefix_xor

Signature:
binary_trie_lex_bound_count_with_prefix_xor(prefixes, n, budget, bound)

Return:
An integer: the number of binary strings x of length exactly n such that all of the following hold.

Definitions:
- prefixes is a list of binary strings. Any nonempty prefix of x that appears in prefixes makes x invalid.
- bound is a binary string of length n. Binary lexicographic order uses '0' < '1'.
- For x = x_1...x_n, let p_i be the integer represented by the first i bits of x, i.e. int(x[:i], 2). Define prefix_xor(x) = p_1 XOR p_2 XOR ... XOR p_n.
- x is valid iff:
  1. no nonempty prefix of x is in prefixes;
  2. x < bound lexicographically;
  3. prefix_xor(x) <= budget.

Input limits:
- 0 <= n <= 60
- 0 <= budget <= 255
- bound has length n
- prefixes contains at most 20 binary strings, each of length at most n
- The largest cases have n = 60, budget = 255, and a small prefixes list. Brute force over all 2^n strings is far too slow; a correct solution must handle all three largest cases in about a second.

Worked example:
binary_trie_lex_bound_count_with_prefix_xor([], 2, 0, '10')
The length-2 strings are '00', '01', '10', '11'. Only '00' and '01' are lexicographically below '10'.
prefix_xor('00') = int('0',2) XOR int('00',2) = 0 XOR 0 = 0 <= 0.
prefix_xor('01') = int('0',2) XOR int('01',2) = 0 XOR 1 = 1 > 0.
So the answer is 1.
'''

ENTRY = "binary_trie_lex_bound_count_with_prefix_xor"


def brute(prefixes, n, budget, bound):
    forbidden = set(prefixes)
    count = 0
    for mask in range(1 << n):
        x = format(mask, "0{}b".format(n)) if n else ""
        ok = True
        for i in range(1, n + 1):
            if x[:i] in forbidden:
                ok = False
                break
        if not ok:
            continue
        if not (x < bound):
            continue
        p = 0
        px = 0
        for ch in x:
            p = (p << 1) | int(ch)
            px ^= p
        if px <= budget:
            count += 1
    return count


def gen_small(rng):
    cases = [
        ([], 0, 0, ""),
        ([], 1, 0, "0"),
        ([], 1, 0, "1"),
        ([], 2, 0, "00"),
        ([], 2, 0, "01"),
        ([], 2, 0, "10"),
        ([], 2, 0, "11"),
        (["0"], 2, 0, "11"),
        (["1"], 2, 0, "11"),
        (["00"], 3, 0, "111"),
        (["01", "10"], 3, 1, "111"),
        (["0", "1"], 2, 5, "11"),
        ([], 3, 0, "000"),
        ([], 3, 7, "111"),
        (["111"], 3, 0, "111"),
        ([], 4, 0, "0000"),
        ([], 4, 15, "1111"),
        (["11"], 4, 3, "1111"),
    ]
    while len(cases) < 28:
        n = rng.randint(0, 5)
        budget = rng.randint(0, 3)
        bound = "".join(rng.choice("01") for _ in range(n))
        prefixes = []
        for i in range(1, n + 1):
            p = "".join(rng.choice("01") for _ in range(i))
            if rng.random() < 0.35:
                prefixes.append(p)
        cases.append((prefixes, n, budget, bound))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 60
        budget = 255
        bound = "".join(rng.choice("01") for _ in range(n))
        prefixes = []
        for _ in range(8):
            length = rng.randint(1, 5)
            prefixes.append("".join(rng.choice("01") for _ in range(length)))
        cases.append((prefixes, n, budget, bound))
    return cases
