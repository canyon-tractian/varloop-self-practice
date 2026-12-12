SPEC = '''
string_range_xor_maximum_query(s, ops)

Maintain a binary string under range XOR updates and answer index queries by bitwise-XOR combinations.

Input:
- s: a string of length n, where each character is '0' or '1'. 0 <= n <= 200000.
- ops: a list of operations, length m, where 0 <= m <= 200000. Each operation is a list of length 3:
  - ["flip", l, r]: XOR every character in s[l:r+1] with 1. Indices are 0-based and inclusive; 0 <= l <= r < n.
  - ["query", i]: ask for the parity (bitwise XOR) of the current characters s[j] over all indices j in [0, n-1] such that (j & i) == i. Indices are 0-based; 0 <= i < n. For i = 0, every j satisfies the condition.

Return:
- A list of integers, one per query operation, in the order the queries appear. Each returned integer is 0 or 1.

Rules:
- Apply operations in the given order.
- The query condition uses bitwise AND on integer indices.
- The solution must handle n = 200000 and m = 200000 in about one second.

Worked example:
string_range_xor_maximum_query("101", [["flip", 0, 1], ["query", 1], ["query", 2], ["query", 3]])
returns [1, 1, 0].
'''

ENTRY = "string_range_xor_maximum_query"

def brute(s, ops):
    a = [int(ch) for ch in s]
    out = []
    for op in ops:
        if op[0] == "flip":
            _, l, r = op
            for j in range(l, r + 1):
                a[j] ^= 1
        elif op[0] == "query":
            _, i = op
            acc = 0
            for j in range(len(a)):
                if (j & i) == i:
                    acc ^= a[j]
            out.append(acc)
        else:
            raise ValueError("unknown operation")
    return out

def gen_small(rng):
    return [
        ("", []),
        ("0", []),
        ("1", []),
        ("1", [["query", 0]]),
        ("0", [["query", 0]]),
        ("10", [["query", 0]]),
        ("11", [["query", 0]]),
        ("101", [["query", 0]]),
        ("101", [["query", 1]]),
        ("101", [["query", 2]]),
        ("101", [["query", 3]]),
        ("111", [["query", 1]]),
        ("111", [["query", 2]]),
        ("111", [["query", 3]]),
        ("101", [["flip", 0, 2], ["query", 0]]),
        ("101", [["flip", 0, 1], ["query", 0]]),
        ("101", [["flip", 0, 1], ["query", 1]]),
        ("101", [["flip", 0, 1], ["query", 2]]),
        ("101", [["flip", 0, 1], ["query", 3]]),
        ("1000", [["query", 4]]),
        ("10000", [["query", 4]]),
        ("10000", [["flip", 0, 4], ["query", 4]]),
        ("1111", [["flip", 0, 3], ["query", 0]]),
        ("1111", [["flip", 0, 1], ["flip", 2, 3], ["query", 0]]),
        ("1111", [["flip", 0, 1], ["flip", 0, 1], ["query", 0]]),
        ("0101", [["query", 1], ["query", 2], ["query", 3]]),
        ("0101", [["flip", 0, 3], ["query", 1], ["query", 2], ["query", 3]]),
        ("1100", [["query", 1], ["query", 2], ["query", 3]]),
        ("1100", [["flip", 0, 1], ["query", 1], ["query", 2]]),
        ("1010", [["query", 1], ["query", 2], ["query", 3]]),
    ]

def gen_large(rng):
    result = []
    for _ in range(3):
        n = 200000
        s = "".join("1" if rng.random() < 0.5 else "0" for _ in range(n))
        ops = []
        for _ in range(200000):
            if rng.random() < 0.5:
                l = rng.randrange(n)
                r = rng.randrange(l, n)
                ops.append(["flip", l, r])
            else:
                i = rng.randrange(n)
                ops.append(["query", i])
        result.append((s, ops))
    return result
