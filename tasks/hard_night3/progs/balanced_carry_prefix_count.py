SPEC = '''
balanced_carry_prefix_count(n, b, carry_limit, target_bit)

Given a nonnegative integer n, a base b (2 <= b <= 16), a nonnegative carry_limit, and target_bit in {0, 1}, consider the base-b representation of n, written most significant digit first: d_1 d_2 ... d_m. For each prefix i = 1..m, let s_i = d_1 + ... + d_i. Define the digit-sum carry of that prefix as c_i = floor((s_i + carry_limit) / b) mod 2. Return the number of prefixes i whose c_i equals target_bit.

Rules:
- n is a nonnegative integer.
- b is an integer from 2 to 16 inclusive.
- carry_limit is a nonnegative integer.
- target_bit is 0 or 1.
- The base-b representation has no leading zeros; for n = 0 the single digit is 0.
- Prefixes are nonempty prefixes of the representation, from the first digit through the full representation.
- Input size limits: m <= 150000 base-b digits; carry_limit < b^3; target_bit in {0, 1}. A correct solution must handle the largest inputs in about one second.

Worked example:
balanced_carry_prefix_count(1234, 10, 5, 1)
Base-10 digits: 1 2 3 4.
Prefix sums: 1, 3, 6, 10.
Carries: floor((1+5)/10)%2 = 0, floor((3+5)/10)%2 = 0, floor((6+5)/10)%2 = 1, floor((10+5)/10)%2 = 1.
Two prefixes have carry 1, so the return value is 2.
'''

ENTRY = "balanced_carry_prefix_count"

def brute(n, b, carry_limit, target_bit):
    if n == 0:
        digits = [0]
    else:
        digits = []
        x = n
        while x:
            digits.append(x % b)
            x //= b
        digits.reverse()

    count = 0
    for i in range(1, len(digits) + 1):
        s = sum(digits[:i])
        c = ((s + carry_limit) // b) % 2
        if c == target_bit:
            count += 1
    return count

def gen_small(rng):
    tuples = [
        (0, 2, 0, 0),
        (0, 10, 3, 1),
        (1, 2, 0, 0),
        (1, 2, 0, 1),
        (7, 8, 0, 0),
        (7, 8, 1, 1),
        (15, 16, 0, 1),
        (255, 10, 9, 1),
        (255, 2, 0, 1),
        (10, 10, 0, 0),
        (99, 10, 10, 1),
        (123, 10, 5, 1),
        (1000, 2, 0, 0),
        (5, 3, 2, 1),
        (8, 3, 1, 0),
        (16, 2, 1, 1),
        (31, 2, 3, 1),
        (63, 2, 4, 0),
        (255, 16, 15, 1),
        (1023, 2, 7, 1),
        (4096, 16, 0, 0),
        (2048, 2, 0, 1),
        (100, 2, 1, 0),
        (7, 2, 1, 1),
        (3, 2, 1, 0),
    ]
    while len(tuples) < 30:
        b = rng.randint(2, 16)
        n = rng.randint(0, 300)
        carry_limit = rng.randint(0, b * b)
        target_bit = rng.randint(0, 1)
        tuples.append((n, b, carry_limit, target_bit))
    return tuples

def gen_large(rng):
    out = []
    for b in (2, 10, 16):
        length = 120000
        if b == 2:
            first = '1'
            alphabet = '01'
        elif b == 10:
            first = rng.choice('123456789')
            alphabet = '0123456789'
        else:
            first = rng.choice('123456789ABCDEF')
            alphabet = '0123456789ABCDEF'
        digits = first + ''.join(rng.choice(alphabet) for _ in range(length - 1))
        n = int(digits, b)
        carry_limit = rng.randint(0, b * b)
        target_bit = rng.randint(0, 1)
        out.append((n, b, carry_limit, target_bit))
    return out
