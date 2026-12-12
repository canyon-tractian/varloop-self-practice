import random

SPEC = '''
online_rank_insert_xor_cutoff_remaining(events)

events is a list of events, processed in order. Each event is one of:
  ["insert", v]       add integer v to a multiset
  ["delete", v]       remove one occurrence of v if present; otherwise no-op
  ["query", x, p]     ask for the number of current elements y such that (y ^ p) >= x

Return a list of integers, one per query, in query order.

Rules:
  - v, x, p are integers in [0, 2^20 - 1].
  - Duplicates are allowed.
  - Queries are answered online, after all previous events have been applied.
  - The predicate for a query is y -> (y ^ p); the cutoff is x.
  - Largest input: up to 100000 events, up to 40000 queries, values/cutoffs/predicates up to 2^20 - 1.
  - A correct solution must finish the largest cases in about a second.

Worked example:
  events = [["insert", 1], ["insert", 2], ["insert", 3], ["query", 2, 0], ["delete", 2], ["query", 2, 0]]
  returns [2, 1]
  Explanation: after the inserts, {1,2,3}; query x=2,p=0 counts y>=2, so 2 elements.
  After deleting 2, {1,3}; query x=2,p=0 counts y>=2, so 1 element.
'''

ENTRY = "online_rank_insert_xor_cutoff_remaining"

def brute(events):
    multiset = []
    answers = []
    for ev in events:
        kind = ev[0]
        if kind == "insert":
            multiset.append(ev[1])
        elif kind == "delete":
            v = ev[1]
            try:
                multiset.remove(v)
            except ValueError:
                pass
        elif kind == "query":
            x = ev[1]
            p = ev[2]
            answers.append(sum(1 for y in multiset if ((y ^ p) >= x)))
        else:
            raise ValueError("unknown event")
    return answers

def gen_small(rng):
    cases = [
        [],
        [["insert", 5], ["query", 0, 0]],
        [["insert", 5], ["query", 6, 0]],
        [["insert", 5], ["query", 5, 0]],
        [["insert", 5], ["delete", 5], ["query", 0, 0]],
        [["delete", 9], ["query", 0, 0]],
        [["insert", 3], ["insert", 3], ["query", 3, 0]],
        [["insert", 1], ["insert", 2], ["insert", 3], ["query", 2, 0]],
        [["query", 0, 0], ["insert", 5], ["query", 0, 0]],
        [["insert", 0], ["query", 0, 0]],
        [["insert", (1 << 20) - 1], ["query", (1 << 20), 0], ["query", (1 << 20) - 1, 0]],
        [["insert", 5], ["query", 5, 5]],
        [["insert", 5], ["query", 4, 1]],
        [["insert", 4], ["insert", 6], ["query", 5, 0]],
        [["insert", 7], ["insert", 7], ["delete", 7], ["query", 7, 0]],
        [["insert", 8], ["query", 9, 3]],
        [["insert", 8], ["query", 12, 3]],
        [["insert", 0], ["query", 0, (1 << 20) - 1]],
        [["insert", 1], ["insert", 2], ["query", 2, 1]],
        [["insert", 2], ["insert", 2], ["delete", 2], ["query", 2, 0]],
        [["insert", 10], ["insert", 20], ["insert", 30], ["query", 20, 0], ["delete", 20], ["query", 20, 0]],
        [["insert", 15], ["query", 16, 1]],
        [["insert", 15], ["query", 15, 1]],
        [["insert", 9], ["insert", 9], ["query", 10, 0]],
        [["insert", 6], ["query", 7, 6]],
    ]
    for _ in range(12):
        events = []
        for _ in range(rng.randint(1, 18)):
            r = rng.random()
            if r < 0.45:
                events.append(["insert", rng.randint(0, 7)])
            elif r < 0.65:
                events.append(["delete", rng.randint(0, 7)])
            else:
                events.append(["query", rng.randint(0, 8), rng.randint(0, 7)])
        cases.append(events)
    return [(events,) for events in cases]

def gen_large(rng):
    cases = []
    for _ in range(3):
        events = []
        for _ in range(100000):
            r = rng.random()
            if r < 0.35:
                events.append(["insert", rng.randrange(0, 1 << 20)])
            elif r < 0.55:
                events.append(["delete", rng.randrange(0, 1 << 20)])
            else:
                events.append(["query", rng.randrange(0, 1 << 20), rng.randrange(0, 1 << 20)])
        cases.append((events,))
    return cases
