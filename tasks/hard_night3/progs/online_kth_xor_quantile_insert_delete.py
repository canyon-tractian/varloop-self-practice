import random

SPEC = '''
online_kth_xor_quantile_insert_delete(events) -> list[int]

Maintain a multiset of nonnegative integers under online insertions and deletions, and answer online queries.

Arguments:
- events: a list of event tuples, processed in order.
  - ("insert", x): insert x into the multiset.
  - ("delete", x): delete one occurrence of x from the multiset. Deletes are only issued when x is present.
  - ("query", k, q): ask for the kth order statistic by xor distance from q.

Rules:
- x and q are integers in [0, 2^20 - 1].
- k is a positive integer and is always valid: 1 <= k <= current size of the multiset.
- The xor distance between x and q is x ^ q, the bitwise xor of nonnegative integers.
- For a query, consider all current elements x and compute d(x, q) = x ^ q. Sort those distances ascending and return the kth smallest distance, 1-based. Ties in distance do not affect the returned value.
- Return a list of integers, one answer per query event, in the order the queries appear.
- Duplicates are allowed in the multiset.
- Size limits: len(events) <= 100000; x and q fit in 20 bits; queries are valid. A solution must handle the largest cases in about a second.

Worked example:
events = [("insert", 5), ("insert", 6), ("query", 1, 3), ("delete", 5), ("query", 1, 3)]
After the inserts the multiset is {5, 6}. For q = 3, distances are 5 ^ 3 = 6 and 6 ^ 3 = 5, so the sorted distances are [5, 6]; the first answer is 5. After deleting 5, the multiset is {6}; for q = 3, 6 ^ 3 = 5, so the second answer is 5.
Return [5, 5].
'''

ENTRY = "online_kth_xor_quantile_insert_delete"

def brute(events):
    multiset = []
    answers = []
    for ev in events:
        if ev[0] == "insert":
            multiset.append(ev[1])
        elif ev[0] == "delete":
            multiset.remove(ev[1])
        elif ev[0] == "query":
            _, k, q = ev
            distances = sorted(x ^ q for x in multiset)
            answers.append(distances[k - 1])
    return answers

def gen_small(rng):
    cases = []
    cases.append(([],))
    cases.append(([("insert", 0), ("query", 1, 0)],))
    cases.append(([("insert", 2 ** 20 - 1), ("query", 1, 2 ** 20 - 1)],))
    cases.append(([("insert", 5), ("insert", 5), ("query", 2, 7)],))
    cases.append(([("insert", 0), ("insert", 2 ** 20 - 1), ("query", 1, 0), ("query", 2, 0)],))
    cases.append(([("insert", 9), ("delete", 9), ("insert", 4), ("query", 1, 15)],))
    cases.append(([("insert", 3), ("insert", 6), ("query", 1, 3), ("query", 2, 3)],))
    cases.append(([("insert", 10), ("insert", 12), ("query", 1, 6), ("query", 2, 6)],))
    cases.append(([("insert", 1), ("insert", 2), ("insert", 3), ("query", 2, 1)],))
    cases.append(([("insert", 7), ("insert", 7), ("insert", 7), ("query", 3, 7)],))
    while len(cases) < 30:
        n = rng.randint(0, 10)
        events = []
        multiset = []
        for _ in range(n):
            r = rng.random()
            if r < 0.45 or not multiset:
                x = rng.randint(0, 15)
                events.append(("insert", x))
                multiset.append(x)
            elif r < 0.75:
                x = rng.choice(multiset)
                events.append(("delete", x))
                multiset.remove(x)
            else:
                k = rng.randint(1, len(multiset))
                q = rng.randint(0, 15)
                events.append(("query", k, q))
        cases.append((events,))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        events = []
        values = []
        counts = {}
        for _ in range(100000):
            r = rng.random()
            if r < 0.55 or not values:
                x = rng.randint(0, 2 ** 20 - 1)
                events.append(("insert", x))
                values.append(x)
                counts[x] = counts.get(x, 0) + 1
            elif r < 0.75:
                i = rng.randrange(len(values))
                x = values[i]
                counts[x] -= 1
                if counts[x] == 0:
                    del counts[x]
                values[i] = values[-1]
                values.pop()
                events.append(("delete", x))
            else:
                k = rng.randint(1, len(values))
                q = rng.randint(0, 2 ** 20 - 1)
                events.append(("query", k, q))
        cases.append((events,))
    return cases
