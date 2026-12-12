SPEC = '''
online_kth_xor_nearest_under_budget(ops, k, budget)

Maintain a dynamic set under inserts and answer kth xor-distance queries to incoming probe points efficiently.

Arguments:
- ops: list of operation tuples. Each tuple is either ('insert', x) or ('query', p).
- k: positive integer, the 1-based rank of the desired distance.
- budget: nonnegative integer; only elements whose xor distance from the probe is <= budget are eligible.

Rules:
- x, p, and budget are 32-bit unsigned integers: 0 <= x,p,budget <= 2**32 - 1.
- Duplicate inserts are ignored.
- Operations are processed in order. A query sees only inserts that appeared before it.
- For a query p, compute d(x) = x XOR p for every currently inserted x. Keep only d(x) <= budget. Sort those distances ascending. Return the kth smallest distance (1-based). If fewer than k eligible elements exist, return None for that query.
- Return a list of answers for all query operations, in query order.

Input size limits:
- len(ops) <= 30000.
- 1 <= k <= 1000.
- The solution must handle the largest sizes in about one second.

Worked example:
ops = [('insert', 5), ('insert', 6), ('query', 1), ('insert', 9), ('query', 1)]
k = 2
budget = 10
First query distances: 5^1=4, 6^1=7 -> kth = 7.
After inserting 9, second query distances: 4, 7, 8 -> kth = 7.
Return [7, 7].

Another example:
ops = [('insert', 1), ('query', 0)]
k = 2
budget = 10
Only one eligible element exists, so return [None].
'''

ENTRY = "online_kth_xor_nearest_under_budget"

def brute(ops, k, budget):
    s = set()
    answers = []
    for op in ops:
        if op[0] == 'insert':
            s.add(op[1])
        elif op[0] == 'query':
            p = op[1]
            ds = [x ^ p for x in s if (x ^ p) <= budget]
            ds.sort()
            if len(ds) < k:
                answers.append(None)
            else:
                answers.append(ds[k - 1])
        else:
            raise ValueError("unknown operation")
    return answers

def gen_small(rng):
    cases = [
        ([], 1, 0),
        ([('query', 3)], 1, 10),
        ([('insert', 5)], 1, 0),
        ([('insert', 5)], 1, 5),
        ([('insert', 5)], 1, 4),
        ([('insert', 5), ('query', 5)], 1, 0),
        ([('insert', 5), ('query', 5)], 2, 0),
        ([('insert', 1), ('insert', 2), ('insert', 3), ('query', 0)], 2, 100),
        ([('insert', 0), ('insert', 15), ('query', 7)], 2, 8),
        ([('insert', 2**32 - 1), ('query', 0)], 1, 2**32 - 1),
        ([('insert', 2**32 - 1), ('query', 2**32 - 1)], 1, 0),
        ([('insert', 9), ('insert', 9), ('query', 1)], 1, 100),
        ([('insert', 12), ('insert', 3), ('query', 9)], 2, 5),
        ([('insert', 5), ('query', 0)], 1, 5),
        ([('insert', 5), ('query', 0)], 1, 4),
    ]
    for _ in range(20):
        n = rng.randint(0, 9)
        ops = []
        for _ in range(n):
            if rng.random() < 0.6:
                ops.append(('insert', rng.randint(0, 31)))
            else:
                ops.append(('query', rng.randint(0, 31)))
        k = rng.randint(1, 4)
        budget = rng.randint(0, 31)
        cases.append((ops, k, budget))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        ops = []
        for _ in range(18000):
            ops.append(('insert', rng.getrandbits(32)))
        for _ in range(6000):
            ops.append(('query', rng.getrandbits(32)))
        k = rng.randint(5, 50)
        budget = rng.getrandbits(32)
        cases.append((ops, k, budget))
    return cases
