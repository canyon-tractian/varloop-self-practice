SPEC = '''
prefix_suffix_xor_embedding_count(n, k, trans, accept, pattern, prefix_xor, suffix_xor)

Count embeddings of a pattern into a finite automaton so that prefix xor and suffix xor constraints both hold.

Input:
- n: length of the pattern string x to be embedded.
- k: number of automaton states, numbered 0..k-1.
- trans: list of k lists, one per state. trans[s][b] is the list of possible next states when state s reads bit b in {0,1}.
- accept: list of accepting states.
- pattern: list of n values, each 0, 1, or 2. A value 0 or 1 fixes x[i] to that bit; a value 2 is a wildcard.
- prefix_xor: required xor of x[0:p], where p = n // 2.
- suffix_xor: required xor of x[p:n].
- xor of an empty string is 0.

An embedding is a binary string x of length n consistent with pattern such that:
1. xor of x[0:p] equals prefix_xor;
2. xor of x[p:n] equals suffix_xor;
3. there exists a path from state 0 on x to a state in accept.

Return the number of such binary strings x as a Python int.

Limits:
- 0 <= n <= 200000.
- 1 <= k <= 64.
- trans has k*2 lists; each list contains at most k state indices.
- accept is a subset of range(k).
- prefix_xor and suffix_xor are 0 or 1.
- A correct solution must handle the largest sizes in about one second.

Worked example:
prefix_suffix_xor_embedding_count(3, 1, [[[0], [0]]], [0], [2, 2, 2], 0, 0) == 2
Here p = 1, so x[0] must be 0 and x[1] xor x[2] must be 0. The two valid strings are 000 and 011.
'''

ENTRY = "prefix_suffix_xor_embedding_count"

def brute(n, k, trans, accept, pattern, prefix_xor, suffix_xor):
    p = n // 2
    wild = [i for i, v in enumerate(pattern) if v == 2]
    accept_set = set(accept)
    count = 0
    for bits in itertools.product([0, 1], repeat=len(wild)):
        x = list(pattern)
        for i, b in zip(wild, bits):
            x[i] = b
        if sum(x[:p]) % 2 != prefix_xor:
            continue
        if sum(x[p:]) % 2 != suffix_xor:
            continue
        reachable = {0}
        for b in x:
            nxt = set()
            for s in reachable:
                nxt.update(trans[s][b])
            reachable = nxt
        if any(s in accept_set for s in reachable):
            count += 1
    return count

def gen_small(rng):
    tuples = [
        (0, 1, [[[], []]], [0], [], 0, 0),
        (0, 1, [[[], []]], [], [], 0, 0),
        (1, 1, [[[0], [0]]], [0], [2], 0, 0),
        (1, 1, [[[0], [0]]], [0], [2], 0, 1),
        (2, 2, [[[0, 1], [1]], [[0], [0, 1]]], [1], [0, 1], 0, 1),
        (3, 2, [[[0], [1]], [[1], [0]]], [0, 1], [2, 2, 2], 0, 0),
        (4, 2, [[[0], [0]], [[1], [1]]], [1], [2, 2, 2, 2], 1, 1),
        (5, 3, [[[0, 1], [2]], [[1], [0, 2]], [[2], [0, 1]]], [2], [2, 0, 2, 1, 2], 1, 0),
        (6, 2, [[[0, 1], [1]], [[0], [0, 1]]], [0], [1, 2, 1, 2, 1, 2], 0, 0),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 5)
        k = rng.randint(1, 3)
        trans = [[[j for j in range(k) if rng.random() < 0.45] for b in [0, 1]] for s in range(k)]
        accept = [s for s in range(k) if rng.random() < 0.35]
        pattern = [rng.choice([0, 1, 2]) for i in range(n)]
        tuples.append((n, k, trans, accept, pattern, rng.randint(0, 1), rng.randint(0, 1)))
    return tuples

def gen_large(rng):
    n = 200000
    k = 64
    trans = [[list(range(k)) for b in [0, 1]] for s in range(k)]
    accept = [k - 1]
    pattern = [2] * n
    return [
        (n, k, trans, accept, pattern, 0, 0),
        (n, k, trans, accept, pattern, 1, 0),
        (n, k, trans, accept, pattern, 1, 1),
    ]
