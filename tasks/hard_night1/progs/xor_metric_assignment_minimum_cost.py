import itertools

SPEC = '''
xor_metric_assignment_minimum_cost(left_vectors, right_vectors, capacities)

You are given two sets of binary codes.

- left_vectors: list of nonnegative integers, one code per left vertex.
- right_vectors: list of nonnegative integers, one code per right vertex.
- capacities: list of nonnegative integers, one capacity per right vertex.

All codes are interpreted as binary strings. The effective bit width is at most 16 bits. The cost of assigning left code x to right code y is the number of differing bits, i.e. popcount(x XOR y).

Every left vertex must be assigned to exactly one right vertex. Right vertex j may receive at most capacities[j] left vertices. The input is guaranteed to be feasible: sum(capacities) >= len(left_vectors). If left_vectors is empty, the answer is 0.

Return the minimum possible total cost over all valid assignments as an integer. Ties are allowed; only the minimum cost is returned.

Limits: len(left_vectors) <= 64, len(right_vectors) <= 64, capacities[i] are integers from 0 to 4, every code is < 2^16, and sum(capacities) >= len(left_vectors). The largest tests have len(left_vectors) = len(right_vectors) = 64, 16-bit codes, and capacities all equal to 1. A correct solution must handle all three largest tests in about one second.

Worked example:
left_vectors = [0b0000, 0b1111]
right_vectors = [0b0001, 0b1110]
capacities = [1, 1]

Cost matrix:
left 0b0000: cost 1 to right 0b0001, cost 3 to right 0b1110
left 0b1111: cost 3 to right 0b0001, cost 1 to right 0b1110

The minimum assignment is left 0b0000 -> right 0b0001 and left 0b1111 -> right 0b1110, with total cost 1 + 1 = 2.
Return 2.
'''

ENTRY = "xor_metric_assignment_minimum_cost"

def brute(left_vectors, right_vectors, capacities):
    n = len(left_vectors)
    m = len(right_vectors)
    best = None
    for assign in itertools.product(range(m), repeat=n):
        used = [0] * m
        ok = True
        for j in assign:
            used[j] += 1
            if used[j] > capacities[j]:
                ok = False
                break
        if not ok:
            continue
        cost = 0
        for x, j in zip(left_vectors, assign):
            cost += bin(x ^ right_vectors[j]).count('1')
        if best is None or cost < best:
            best = cost
    if best is None:
        return -1
    return best

def gen_small(rng):
    cases = [
        ([], [], []),
        ([], [0b1], [1]),
        ([0b0], [0b0], [1]),
        ([0b1], [0b0], [1]),
        ([0b1], [0b1], [1]),
        ([0b1, 0b1], [0b0, 0b1], [1, 1]),
        ([0b0, 0b0], [0b1, 0b1], [1, 1]),
        ([0b0, 0b1], [0b1, 0b0], [1, 1]),
        ([0b0, 0b1], [0b0, 0b1], [2, 0]),
        ([0b1], [0b0, 0b1], [2, 0]),
        ([0b1, 0b0], [0b1, 0b0], [1, 1]),
        ([0b111, 0b000], [0b111, 0b000], [1, 1]),
        ([0b101, 0b010], [0b011, 0b100], [1, 1]),
        ([0b0], [0b0], [5]),
        ([0b1, 0b1, 0b1], [0b0, 0b1], [2, 1]),
        ([0b0, 0b0, 0b0], [0b1, 0b1], [2, 1]),
        ([0b111, 0b000], [0b111, 0b111], [1, 1]),
    ]
    for _ in range(20):
        n = rng.randint(0, 4)
        m = rng.randint(1, 3)
        k = rng.randint(1, 3)
        mask = (1 << k) - 1
        left = [rng.randint(0, mask) for _ in range(n)]
        right = [rng.randint(0, mask) for _ in range(m)]
        caps = [rng.randint(0, 2) for _ in range(m)]
        if sum(caps) < n:
            caps[0] += n - sum(caps)
        cases.append((left, right, caps))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 64
        m = 64
        k = 16
        mask = (1 << k) - 1
        left = [rng.randint(0, mask) for _ in range(n)]
        right = [rng.randint(0, mask) for _ in range(m)]
        caps = [1] * m
        cases.append((left, right, caps))
    return cases
