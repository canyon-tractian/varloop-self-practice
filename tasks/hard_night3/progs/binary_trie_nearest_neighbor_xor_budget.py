SPEC = '''binary_trie_nearest_neighbor_xor_budget(states, query, mask, budget)

Given a list of nonnegative integers `states`, a nonnegative integer `query`, a nonnegative integer `mask`, and a nonnegative integer `budget`, compute the bit-pruned XOR neighbor distance

    d(s, query) = popcount((s XOR query) & mask)

where popcount is the number of set bits. A state is admissible when d(s, query) <= budget. Return the admissible state with the smallest distance. If several states tie, return the smaller integer. If no state is admissible, return None.

Input limits: 0 <= len(states) <= 5_000_000; all integers are 64-bit nonnegative; mask may be 0; budget may be 0 or larger than the maximum possible distance. The solution must handle the largest inputs in about one second.

Worked example:
binary_trie_nearest_neighbor_xor_budget([0b1111, 0b0000], 0b1000, 0b1111, 1) returns 0.
'''

ENTRY = "binary_trie_nearest_neighbor_xor_budget"

def brute(states, query, mask, budget):
    best = None
    best_dist = None
    for s in states:
        d = ((s ^ query) & mask).bit_count()
        if d <= budget:
            if best is None or d < best_dist or (d == best_dist and s < best):
                best = s
                best_dist = d
    return best

def gen_small(rng):
    tuples = [
        ([], 0, 0, 0),
        ([], 5, 7, 3),
        ([7], 7, 7, 0),
        ([7], 8, 7, 0),
        ([0, 8], 8, 8, 1),
        ([0, 12], 8, 15, 1),
        ([5, 9], 7, 0, 0),
        ([3, 5], 7, 7, 10),
        ([1, 2, 3], 0, 7, 1),
        ([0b1000000], 0, 0b1000000, 1),
        ([0b1010, 0b1100], 0b1000, 0b1111, 1),
        ([0b1111, 0b0000], 0b1000, 0b1111, 1),
        ([0b0101], 0b1000, 0b0011, 0),
        ([0b1001], 0b1000, 0b0001, 1),
        ([0b1100, 0b0000], 0b1000, 0b1111, 1),
        ([0b1111], 0b0000, 0b1111, 0),
        ([0b0000], 0b1111, 0b1111, 4),
    ]
    for _ in range(40):
        n = rng.randint(0, 6)
        states = [rng.randint(0, 15) for _ in range(n)]
        query = rng.randint(0, 15)
        mask = rng.randint(0, 15)
        budget = rng.randint(0, 4)
        tuples.append((states, query, mask, budget))
    return tuples

def gen_large(rng):
    tuples = []
    n = 5_000_000
    for _ in range(3):
        query = rng.getrandbits(64)
        mask = rng.getrandbits(64)
        budget = rng.choice([0, 1, 2])
        states = [query]
        for _ in range(n - 1):
            states.append(query ^ rng.getrandbits(6))
        tuples.append((states, query, mask, budget))
    return tuples
