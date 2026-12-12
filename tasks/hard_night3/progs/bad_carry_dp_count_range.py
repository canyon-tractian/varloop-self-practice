SPEC = '''
bad_carry_dp_count_range(lo, hi, forbidden_positions)

Count integers n in the inclusive integer range [lo, hi] such that doubling n digit-by-digit from the least significant digit generates no carry at any position listed in forbidden_positions.

Rules:
- Write n in decimal without leading zeros. Let d_0 be the units digit, d_1 the tens digit, and so on.
- Process positions i = 0, 1, 2, ... with incoming carry c_i, initially c_0 = 0.
- For position i, let d_i be the i-th digit of n, or 0 if i is beyond the most significant digit.
- Compute s_i = 2*d_i + c_i. The outgoing carry is c_{i+1} = 1 if s_i >= 10, otherwise 0.
- A carry at position i is c_{i+1} = 1.
- If i is in forbidden_positions and c_{i+1} = 1, then n is rejected. Otherwise n is accepted.
- Return the number of accepted integers.

Input size limits:
- 0 <= lo <= hi <= 10**18.
- forbidden_positions is a list of distinct integers from 0 to 18 inclusive.
- The solution must handle the largest allowed sizes in about a second.

Worked example:
bad_carry_dp_count_range(0, 20, [0]) == 11
'''

ENTRY = "bad_carry_dp_count_range"

def brute(lo, hi, forbidden_positions):
    if lo > hi:
        return 0
    forbidden = set(forbidden_positions)
    count = 0
    for n in range(lo, hi + 1):
        digits = [int(ch) for ch in str(n)[::-1]]
        carry = 0
        rejected = False
        for i in range(len(digits)):
            s = 2 * digits[i] + carry
            outgoing = 1 if s >= 10 else 0
            if i in forbidden and outgoing:
                rejected = True
                break
            carry = outgoing
        if not rejected:
            count += 1
    return count

def gen_small(rng):
    tuples = [
        (5, 4, []),
        (10, 9, [0]),
        (7, 7, []),
        (7, 7, [0]),
        (0, 0, [0]),
        (0, 0, [5]),
        (0, 9, [0]),
        (0, 9, [1]),
        (0, 19, [0]),
        (0, 19, [1]),
        (0, 99, [0, 1]),
        (0, 99, [0, 1, 2]),
        (10, 20, [0]),
        (10, 20, [1]),
        (0, 99, [0, 1, 2, 3]),
        (95, 105, [0, 1]),
        (99, 100, [0, 1]),
        (98, 100, [1]),
        (0, 99, [2]),
        (0, 99, [0, 2]),
        (5, 15, [0, 1]),
        (50, 60, [0, 1]),
        (0, 99, [0, 1, 2, 3, 4]),
        (123, 130, [0, 1, 2]),
        (0, 127, [0, 1, 2, 3]),
    ]
    for _ in range(10):
        lo = rng.randint(0, 80)
        hi = lo + rng.randint(0, 30)
        k = rng.randint(0, 3)
        forb = sorted(rng.sample(range(0, 4), k))
        tuples.append((lo, hi, forb))
    return tuples

def gen_large(rng):
    return [
        (0, 10 ** 18, list(range(19))),
        (10 ** 17, 10 ** 18, [0, 5, 10, 15]),
        (0, 10 ** 18, [18]),
    ]
