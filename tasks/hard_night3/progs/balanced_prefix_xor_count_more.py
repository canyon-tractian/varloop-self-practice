import random

SPEC = '''
balanced_prefix_xor_count_more(s: str, mask: str, allowed: list[int]) -> int

Given a bit string s and a fixed bit string mask of the same length n, where each character is '0' or '1', consider every prefix length i from 0 to n. For prefix i, compute its xor weight relative to mask as the number of indices j < i such that s[j] != mask[j].

Return the number of distinct values v in allowed such that v equals the xor weight of at least one prefix i in [0, n].

Rules:
- s and mask have the same length n.
- allowed is a list of nonnegative integers; values outside [0, n] can occur but can never match a prefix weight.
- Prefix length 0 is allowed and has xor weight 0.
- Count distinct allowed values, not the number of prefixes.

Input limits:
- 0 <= n <= 200000.
- 0 <= len(allowed) <= 1000.
- allowed values are nonnegative integers.
- A solution must handle the largest inputs in about one second.

Worked example:
s = "101", mask = "110", allowed = [0, 1, 2]
Prefix weights for i = 0,1,2,3 are: 0, 0, 1, 2.
The distinct weights are {0, 1, 2}; all are in allowed, so the return value is 3.
'''

ENTRY = "balanced_prefix_xor_count_more"

def brute(s, mask, allowed):
    allowed_set = set(allowed)
    n = len(s)
    weights = set()
    for i in range(n + 1):
        weight = 0
        for j in range(i):
            if s[j] != mask[j]:
                weight += 1
        if weight in allowed_set:
            weights.add(weight)
    return len(weights)

def gen_small(rng):
    cases = [
        ("", "", []),
        ("", "", [0]),
        ("0", "0", [0]),
        ("0", "1", [0, 1]),
        ("1", "1", [0]),
        ("1", "0", [1]),
        ("01", "01", [0]),
        ("01", "10", [0, 1, 2]),
        ("11", "00", [0, 1, 2]),
        ("00", "11", [0, 1, 2]),
        ("101", "110", [0, 1, 2]),
        ("101", "110", [2]),
        ("101", "110", [3]),
        ("111", "000", [1, 2, 3]),
        ("000", "111", [0, 1, 2, 3]),
        ("010", "101", [0, 1, 2, 3]),
        ("001", "110", [0, 1, 2, 3]),
        ("100", "001", [0, 1, 2, 3]),
    ]
    for _ in range(12):
        n = rng.randint(0, 6)
        s = "".join(rng.choice("01") for _ in range(n))
        mask = "".join(rng.choice("01") for _ in range(n))
        allowed = sorted({rng.randint(0, n) for _ in range(rng.randint(0, 3))})
        cases.append((s, mask, allowed))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        s = "".join(rng.choice("01") for _ in range(n))
        mask = "".join(rng.choice("01") for _ in range(n))
        allowed = [0, 1, 2, 3, 4, 5, 10, 100, 1000, n]
        cases.append((s, mask, allowed))
    return cases
