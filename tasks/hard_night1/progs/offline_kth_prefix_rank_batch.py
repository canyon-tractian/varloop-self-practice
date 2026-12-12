SPEC = '''
offline_kth_prefix_rank_batch(items, queries)

items is a list of [key, value] pairs. Every key is a binary string of the same length L (0 <= L <= 20). value is an integer.
queries is a list of [prefix, k] pairs. prefix is a binary string of length p with 0 <= p <= L. k is an integer.
For each query, consider all items whose key starts with prefix. Return the kth smallest value among those candidates, 1-based. If k < 1, prefix is longer than L, or fewer than k candidates exist, return None for that query. Otherwise return the value.
Return a list with one entry per query, in query order.
Limits: L <= 20, len(items) <= 100000, len(queries) <= 100000, k may be any integer, values are integers in the range -10^9..10^9. All keys have the same length. The solution must handle the largest sizes in about one second.
Worked example: items=[["001", 10], ["010", 5], ["011", 7], ["100", 9]], queries=[["0", 2], ["01", 1], ["1", 2], ["00", 5]] returns [7, 5, None, None].
'''

ENTRY = "offline_kth_prefix_rank_batch"

def brute(items, queries):
    out = []
    for query in queries:
        prefix, k = query
        if not isinstance(k, int) or k < 1:
            out.append(None)
            continue
        vals = []
        for item in items:
            key, value = item
            if key.startswith(prefix):
                vals.append(value)
        if k > len(vals):
            out.append(None)
        else:
            vals.sort()
            out.append(vals[k - 1])
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([], [["", 1], ["0", 1]]),
        ([["0", 5]], [["", 1]]),
        ([["0", 5]], [["", 2]]),
        ([["0", 5]], [["", 0]]),
        ([["0", 5]], [["", -1]]),
        ([["00", 10], ["01", 20], ["10", 30]], [["", 2]]),
        ([["00", 10], ["01", 20], ["10", 30]], [["0", 2]]),
        ([["00", 10], ["01", 20], ["10", 30]], [["0", 3]]),
        ([["00", 10], ["01", 20], ["10", 30]], [["1", 1]]),
        ([["00", 10], ["01", 20], ["10", 30]], [["11", 1]]),
        ([["00", 10], ["01", 20], ["10", 30]], [["00", 1]]),
        ([["00", 10], ["01", 20], ["10", 30]], [["01", 1]]),
        ([["00", 7], ["01", 7], ["10", 7]], [["", 2], ["", 3]]),
        ([["0", -10**9], ["1", 10**9]], [["", 1], ["", 2]]),
        ([["101", 42]], [["101", 1], ["10", 1]]),
        ([["0", 3], ["1", 4]], [["", 2]]),
        ([["0", 3], ["1", 4]], [["", 3]]),
        ([["11", 99]], [["1", 1]]),
        ([["000", 1], ["001", 2], ["010", 3], ["011", 4]], [["00", 2], ["01", 1], ["1", 1]]),
        ([["10", 8], ["11", 8], ["00", 8]], [["", 1], ["", 2], ["", 3]]),
        ([["111", 100], ["110", 50], ["101", 75]], [["1", 2], ["11", 1], ["10", 1]]),
    ]
    for _ in range(12):
        L = rng.randint(1, 3)
        n = rng.randint(0, 5)
        items = []
        for _ in range(n):
            key = "".join(rng.choice("01") for _ in range(L))
            value = rng.randint(-20, 20)
            items.append([key, value])
        q = rng.randint(0, 5)
        queries = []
        for _ in range(q):
            p = rng.randint(0, L)
            prefix = "".join(rng.choice("01") for _ in range(p))
            k = rng.randint(-1, n + 2)
            queries.append([prefix, k])
        cases.append((items, queries))
    return cases

def gen_large(rng):
    cases = []
    L = 20
    n = 100000
    q = 100000
    for _ in range(3):
        items = []
        for _ in range(n):
            key = "".join(rng.choice("01") for _ in range(L))
            value = rng.randint(-10**9, 10**9)
            items.append([key, value])
        queries = []
        for _ in range(q):
            p = rng.randint(0, L)
            prefix = "".join(rng.choice("01") for _ in range(p))
            k = rng.randint(-1, n + 5)
            queries.append([prefix, k])
        cases.append((items, queries))
    return cases
