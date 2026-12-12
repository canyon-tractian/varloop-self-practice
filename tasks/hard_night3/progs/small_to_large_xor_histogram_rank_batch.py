SPEC = '''
small_to_large_xor_histogram_rank_batch(groups, queries)

Task:
- groups is a list of at most 5 multisets. Each multiset is a list of at most 20000 nonnegative integers, each integer < 2^18.
- For a multiset S, define its XOR histogram H_S(x) for x in [0, 2^18) as the number of ordered pairs (a, b) in S x S such that (a XOR b) == x.
- queries is a list of at most 50 tuples (i, k), where 0 <= i < len(groups) and 1 <= k <= 2^18.
- For query (i, k), return the kth largest value of H_{groups[i]} over all x in [0, 2^18). Equivalently, sort all histogram counts in descending order and return the kth count. If k is larger than the number of x with nonzero count, return 0.
- Return a list of integers, one per query, in the same order.

Rules:
- Arguments and return values are plain Python literals.
- Use only the allowed modules.
- The solution must handle the largest sizes in about a second.

Worked example:
groups = [[1, 2, 3]]
queries = [(0, 1), (0, 2), (0, 4), (0, 5)]
Output: [3, 2, 2, 0]
Reason: H(0)=3, H(1)=2, H(2)=2, H(3)=2, all other H(x)=0. The nonzero counts sorted descending are [3, 2, 2, 2]; the 5th largest count is 0.
'''

ENTRY = "small_to_large_xor_histogram_rank_batch"

def brute(groups, queries):
    answers = []
    for i, k in queries:
        S = groups[i]
        H = {}
        for a in S:
            for b in S:
                x = a ^ b
                H[x] = H.get(x, 0) + 1
        counts = list(H.values())
        if k <= len(counts):
            counts.sort(reverse=True)
            answers.append(counts[k - 1])
        else:
            answers.append(0)
    return answers

def gen_small(rng):
    tuples = []
    edge_cases = [
        ([], []),
        ([[]], [(0, 1)]),
        ([[5]], [(0, 1), (0, 2)]),
        ([[1, 1, 1]], [(0, 1), (0, 2), (0, 3), (0, 4)]),
        ([[0, 262143]], [(0, 1), (0, 2)]),
        ([[3, 3, 5, 5]], [(0, 1), (0, 2), (0, 3)]),
        ([[1, 2, 3]], [(0, 1), (0, 2), (0, 3), (0, 4)]),
        ([[7, 7, 7, 7]], [(0, 1), (0, 2), (0, 3)]),
        ([[0, 0, 0, 0, 0]], [(0, 1), (0, 2)]),
        ([[10, 20, 30, 40]], [(0, 1), (0, 2), (0, 3), (0, 4)]),
    ]
    for groups, queries in edge_cases:
        tuples.append((groups, queries))

    while len(tuples) < 25:
        n_groups = rng.randint(1, 3)
        groups = []
        for _ in range(n_groups):
            n = rng.randint(0, 5)
            groups.append([rng.randint(0, 15) for _ in range(n)])
        n_queries = rng.randint(1, 4)
        queries = []
        for _ in range(n_queries):
            i = rng.randrange(n_groups)
            k = rng.randint(1, 20)
            queries.append((i, k))
        tuples.append((groups, queries))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        groups = []
        for _ in range(3):
            n = 20000
            groups.append([rng.randint(0, (1 << 18) - 1) for _ in range(n)])
        queries = []
        for _ in range(30):
            i = rng.randrange(len(groups))
            k = rng.randint(1, 1000)
            queries.append((i, k))
        tuples.append((groups, queries))
    return tuples
