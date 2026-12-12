import random

SPEC = '''
online_xor_nearest_kth_witness(anchor, stream, k)

Given a fixed nonnegative integer anchor, a stream of nonnegative integers, and a positive integer k, process the stream left to right. After each prefix, compute the xor distance between anchor and every value in that prefix, and return the kth smallest such distance.

Return value:
- A list of length len(stream).
- For prefix i (1-based), if i < k, the entry is None.
- Otherwise, the entry is the kth smallest xor distance among anchor ^ stream[0], ..., anchor ^ stream[i-1].
- kth smallest means 1-based ordering by distance.
- If k > len(stream), every entry is None.

Rules:
- Distances are ordinary xor results, not absolute differences.
- Prefixes are processed in stream order; later values do not affect earlier outputs.
- Ties are allowed and count with multiplicity.
- Input limits: 0 <= len(stream) <= 100000; 0 <= anchor <= 262143; 0 <= stream[i] <= 262143; k is a positive integer and may exceed len(stream).
- The solution must handle the largest inputs in about one second.

Worked example:
online_xor_nearest_kth_witness(5, [3, 6, 1], 2)
Distances are 5^3=6, 5^6=3, 5^1=4.
Prefix 1: [6], k=2 -> None.
Prefix 2: [6, 3], sorted [3, 6], 2nd smallest -> 6.
Prefix 3: [6, 3, 4], sorted [3, 4, 6], 2nd smallest -> 4.
Return [None, 6, 4].
'''

ENTRY = "online_xor_nearest_kth_witness"


def brute(anchor, stream, k):
    result = []
    seen = []
    for value in stream:
        seen.append(anchor ^ value)
        if len(seen) < k:
            result.append(None)
        else:
            result.append(sorted(seen)[k - 1])
    return result


def gen_small(rng):
    cases = [
        (0, [], 1),
        (5, [], 3),
        (7, [7], 1),
        (7, [7], 2),
        (0, [0], 1),
        (0, [0], 2),
        (0b1010, [0b0101, 0b1111], 1),
        (0b1010, [0b0101, 0b1111], 2),
        (0b1010, [0b0101, 0b1111], 3),
        (0b1111, [0b0000, 0b0000, 0b1111], 2),
        (0b1111, [0b0000, 0b0000, 0b1111], 3),
        (0b1111, [0b0000, 0b0000, 0b1111], 4),
        (0, [1, 2, 3, 4, 5], 3),
        (0, [8, 4, 2, 1], 2),
        (0b111111, [0b000000, 0b111111, 0b101010], 2),
        (0b101010, [0b010101, 0b101010, 0b010101], 2),
        (0b111, [0b000, 0b111, 0b111, 0b000], 2),
        (0b111, [0b000, 0b111, 0b111, 0b000], 4),
        (0b1000, [0b0111, 0b0111, 0b1000], 2),
        (0b1000, [0b0111, 0b0111, 0b1000], 3),
    ]
    for _ in range(12):
        n = rng.randint(0, 6)
        anchor = rng.randint(0, 15)
        stream = [rng.randint(0, 15) for _ in range(n)]
        k = rng.randint(1, max(1, n + 2))
        cases.append((anchor, stream, k))
    return cases


def gen_large(rng):
    n = 100000
    max_value = 262143
    cases = []
    for k in (1, n // 2, n):
        anchor = rng.randint(0, max_value)
        stream = [rng.randint(0, max_value) for _ in range(n)]
        cases.append((anchor, stream, k))
    return cases
