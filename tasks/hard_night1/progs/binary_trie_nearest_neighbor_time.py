SPEC = '''
binary_trie_nearest_neighbor_time(stream, queries)

You are given two lists of nonnegative integers:
- stream: length n, the integers inserted into a set in order.
- queries: length m, the values asked about in order.

Process the two lists in lockstep by index i = 0, 1, 2, ...:
- if i < n, insert stream[i] into the current set S;
- if i < m, compute the xor distance from queries[i] to the nearest element of S.

The xor distance between two nonnegative integers a and b is the number of 1-bits in the binary representation of a XOR b. If S is empty when a query is answered, the answer for that query is -1. Otherwise return the minimum xor distance over all elements currently in S. If there are multiple nearest elements, their distances are equal, so any choice is fine.

Return a list of length m containing the m answers in query order.

Rules:
- n and m are between 0 and 200000 inclusive.
- Every integer in stream and queries is between 0 and 2**30 - 1 inclusive.
- The solution must handle the largest sizes in about one second.
- Arguments and return values are plain Python literals.

Worked example:
binary_trie_nearest_neighbor_time([1, 2], [3, 0])
Process i=0: insert 1, so S={1}; query 3 has xor distance popcount(3 XOR 1)=popcount(2)=1.
Process i=1: insert 2, so S={1,2}; query 0 has distances popcount(0 XOR 1)=1 and popcount(0 XOR 2)=1, so the answer is 1.
Return [1, 1].
'''

ENTRY = "binary_trie_nearest_neighbor_time"

def brute(stream, queries):
    s = []
    answers = []
    for i in range(max(len(stream), len(queries))):
        if i < len(stream):
            s.append(stream[i])
        if i < len(queries):
            if not s:
                answers.append(-1)
            else:
                q = queries[i]
                answers.append(min(bin(q ^ x).count("1") for x in s))
    return answers

def gen_small(rng):
    tuples = [
        ([], []),
        ([], [5]),
        ([], [0, 7, 2**30 - 1]),
        ([7], []),
        ([7], [7]),
        ([7], [8]),
        ([1], [2]),
        ([1, 2], [3, 0]),
        ([0, 3], [1]),
        ([0, 2], [1]),
        ([5, 5, 5], [5]),
        ([1, 2, 4, 8], [15]),
        ([2**30 - 1], [0]),
        ([0, 2**30 - 1], [2**30 - 1]),
        ([3, 6, 9], [3, 6, 9, 12]),
        ([1, 1, 2], [2, 1, 3]),
        ([9, 3, 6], [0]),
        ([15, 10, 5], [7]),
        ([2, 4, 8, 16], [31]),
        ([0], [0, 1, 2, 3]),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 5)
        m = rng.randint(0, 5)
        stream = [rng.randint(0, 15) for _ in range(n)]
        queries = [rng.randint(0, 15) for _ in range(m)]
        tuples.append((stream, queries))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        stream = [rng.getrandbits(30) for _ in range(200000)]
        queries = [rng.getrandbits(30) for _ in range(200000)]
        tuples.append((stream, queries))
    return tuples
