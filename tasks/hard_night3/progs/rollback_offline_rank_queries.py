SPEC = '''
rollback_offline_rank_queries(n, events)

You are given n items with indices 0 through n-1 and a sequence of events.
Each event is a list:
- ["insert", i, key]: insert item i with integer key. If i is already inserted, this is a no-op.
- ["delete", i]: delete item i. If i is not inserted, this is a no-op.
- ["rank", i]: ask for the rank of item i among currently inserted items.

Return a list of integers, one answer per "rank" event, in event order.
The rank of item i is 1-based position of i in the order of currently inserted items
sorted by (key, index), where index breaks ties. If i is not currently inserted,
the answer is 0.

Limits: 0 <= n <= 30000, len(events) <= 60000, keys are integers in
[-1000000000, 1000000000]. The solution must handle the largest sizes in about
a second.

Worked example:
n = 3
events = [
    ["insert", 0, 10],
    ["insert", 1, 5],
    ["insert", 2, 10],
    ["rank", 0],
    ["rank", 1],
    ["rank", 2],
    ["delete", 1],
    ["rank", 0],
    ["rank", 2]
]
After the inserts, the order is (5, 1), (10, 0), (10, 2), so the first three
answers are 2, 1, 3. After deleting item 1, the order is (10, 0), (10, 2), so
the last two answers are 1, 2.
Return [2, 1, 3, 1, 2].
'''

ENTRY = "rollback_offline_rank_queries"

def brute(n, events):
    present = {}
    answers = []
    for ev in events:
        op = ev[0]
        if op == "insert":
            i, key = ev[1], ev[2]
            if i not in present:
                present[i] = key
        elif op == "delete":
            i = ev[1]
            present.pop(i, None)
        elif op == "rank":
            i = ev[1]
            if i not in present:
                answers.append(0)
                continue
            ordered = sorted(((key, idx) for idx, key in present.items()))
            for pos, (key, idx) in enumerate(ordered, start=1):
                if idx == i:
                    answers.append(pos)
                    break
        else:
            raise ValueError("unknown event")
    return answers

def gen_small(rng):
    return [
        (0, []),
        (1, [["rank", 0]]),
        (1, [["insert", 0, 5], ["rank", 0]]),
        (2, [["insert", 0, 5], ["insert", 1, 5], ["rank", 0], ["rank", 1]]),
        (2, [["insert", 0, 5], ["insert", 1, 5], ["delete", 0], ["rank", 1], ["rank", 0]]),
        (2, [["delete", 0]]),
        (2, [["insert", 0, 5], ["insert", 0, 9], ["rank", 0]]),
        (2, [["insert", 0, -5], ["insert", 1, -5], ["rank", 0], ["rank", 1]]),
        (3, [["insert", 0, 10], ["insert", 1, 20], ["insert", 2, 30], ["rank", 2], ["rank", 0], ["rank", 1]]),
        (3, [["insert", 0, 10], ["insert", 1, 20], ["insert", 2, 30], ["delete", 1], ["rank", 0], ["rank", 1], ["rank", 2]]),
        (3, [["insert", 0, 10], ["insert", 1, 20], ["insert", 2, 30], ["delete", 0], ["delete", 2], ["rank", 1]]),
        (2, [["insert", 0, 0], ["insert", 1, 0], ["rank", 0], ["rank", 1]]),
        (4, [["insert", 0, 1], ["insert", 1, 2], ["insert", 2, 3], ["insert", 3, 4], ["delete", 1], ["delete", 3], ["rank", 0], ["rank", 1], ["rank", 2], ["rank", 3]]),
        (2, [["insert", 0, 7], ["insert", 1, 7], ["delete", 1], ["insert", 1, 8], ["rank", 0], ["rank", 1]]),
        (2, [["insert", 0, 7], ["insert", 1, 7], ["delete", 1], ["insert", 1, 6], ["rank", 0], ["rank", 1]]),
        (1, [["insert", 0, -1000000000], ["rank", 0]]),
        (1, [["insert", 0, 1000000000], ["rank", 0]]),
        (3, [["insert", 0, 5], ["insert", 1, 5], ["insert", 2, 5], ["rank", 0], ["rank", 1], ["rank", 2]]),
        (3, [["insert", 0, 5], ["insert", 1, 5], ["insert", 2, 5], ["delete", 1], ["rank", 0], ["rank", 1], ["rank", 2]]),
        (2, [["insert", 0, 1], ["insert", 1, 2], ["rank", 0], ["rank", 1], ["rank", 0]]),
        (2, [["delete", 1], ["insert", 1, 9], ["rank", 1]]),
        (2, [["insert", 0, 9], ["insert", 1, 9], ["delete", 0], ["delete", 1], ["rank", 0], ["rank", 1]]),
        (2, [["insert", 0, 9], ["insert", 1, 9], ["delete", 0], ["delete", 1], ["insert", 0, 1], ["rank", 0]]),
        (3, [["insert", 0, 3], ["insert", 1, 1], ["insert", 2, 2], ["rank", 0], ["rank", 1], ["rank", 2]]),
        (3, [["insert", 0, 3], ["insert", 1, 1], ["insert", 2, 2], ["delete", 1], ["rank", 0], ["rank", 1], ["rank", 2]]),
        (2, [["insert", 0, 5], ["insert", 1, 5], ["delete", 0], ["delete", 1], ["insert", 0, 5], ["insert", 1, 5], ["rank", 0], ["rank", 1]]),
        (2, [["insert", 0, 5], ["insert", 1, 5], ["delete", 0], ["insert", 0, 6], ["rank", 0], ["rank", 1]]),
        (2, [["insert", 0, 5], ["insert", 1, 5], ["delete", 1], ["insert", 1, 4], ["rank", 0], ["rank", 1]]),
        (2, [["insert", 0, 5], ["insert", 1, 5], ["rank", 0], ["delete", 0], ["rank", 0], ["rank", 1]]),
        (2, [["insert", 0, 5], ["insert", 1, 5], ["rank", 1], ["rank", 0]])
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 30000
        events = []
        for _ in range(60000):
            r = rng.random()
            i = rng.randrange(n)
            if r < 0.35:
                key = rng.randint(-1000000000, 1000000000)
                events.append(["insert", i, key])
            elif r < 0.65:
                events.append(["delete", i])
            else:
                events.append(["rank", i])
        cases.append((n, events))
    return cases
