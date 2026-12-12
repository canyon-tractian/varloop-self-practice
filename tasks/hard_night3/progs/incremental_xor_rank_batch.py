SPEC = '''
incremental_xor_rank_batch(inserts, batch_sizes)

inserts is a list of non-negative integers appended in order.
batch_sizes is a list of positive integers whose sum equals len(inserts).
The inserts are divided into consecutive batches of the given sizes.

For batch j (1-based), let x_j be the bitwise XOR of the inserts in that batch.
Let rank_j = 1 + |{ k < j : x_k < x_j }|. Ties receive the same rank.
Return a list of length len(batch_sizes), where element j is rank_j % 2.

Rules:
- inserts may be empty; then batch_sizes must be empty and the return value is [].
- batch_sizes entries are positive integers and sum to len(inserts).
- inserts values are integers from 0 to 2**31 - 1.
- len(inserts) <= 160000 and len(batch_sizes) <= 8000.
- The solution must handle the largest sizes in about a second.

Worked example:
inserts = [1, 2, 3, 4]
batch_sizes = [2, 2]
x_1 = 1 ^ 2 = 3
x_2 = 3 ^ 4 = 7
rank_1 = 1, rank_2 = 1 + 1 = 2
return [1, 0]
'''

ENTRY = "incremental_xor_rank_batch"

def brute(inserts, batch_sizes):
    xs = []
    pos = 0
    for size in batch_sizes:
        value = 0
        for _ in range(size):
            value ^= inserts[pos]
            pos += 1
        xs.append(value)
    out = []
    for j in range(len(xs)):
        rank = 1 + sum(1 for k in range(j) if xs[k] < xs[j])
        out.append(rank % 2)
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([0], [1]),
        ([7], [1]),
        ([1, 2], [1, 1]),
        ([1, 1, 1, 1], [2, 2]),
        ([5, 5, 5, 5], [2, 2]),
        ([2**31 - 1, 0], [1, 1]),
        ([0, 2**31 - 1], [1, 1]),
        ([9, 9, 9, 9, 9], [5]),
        ([3, 4, 5, 6], [1, 1, 1, 1]),
        ([1, 2, 3, 4, 5, 6], [3, 3]),
        ([10, 20, 30, 40, 50, 60], [2, 4]),
        ([1, 1, 2, 2, 3, 3], [2, 2, 2]),
        ([8, 4, 2, 1], [4]),
        ([6, 6, 3, 3], [2, 2]),
        ([15, 7, 8, 9], [2, 2]),
        ([2, 3, 5, 7, 11], [5]),
        ([4, 4, 4, 4, 4, 4], [3, 3]),
        ([1, 2, 4, 8, 16], [1, 1, 1, 1, 1]),
        ([100, 200, 300], [1, 1, 1]),
    ]
    for _ in range(10):
        n = rng.randint(0, 12)
        if n == 0:
            m = 0
        else:
            m = rng.randint(1, n)
        sizes = [1] * m
        extra = n - m
        for _ in range(extra):
            sizes[rng.randrange(m)] += 1
        inserts = [rng.randint(0, 50) for _ in range(n)]
        cases.append((inserts, sizes))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 160000
        m = 8000
        sizes = [1] * m
        extra = n - m
        for _ in range(extra):
            sizes[rng.randrange(m)] += 1
        inserts = [rng.randint(0, 2**31 - 1) for _ in range(n)]
        cases.append((inserts, sizes))
    return cases
