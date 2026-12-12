SPEC = '''
online_xor_quantile_distance_query(events)

You are given a list of online events. Each event is one of:
  ('insert', x): add x to the current multiset.
  ('delete', x): remove one occurrence of x from the current multiset.
      The input is guaranteed to contain at least one occurrence when a delete is issued.
  ('query', k, q): answer the kth smallest xor distance from q to the current multiset.

For a multiset S and query value q, the xor distance between a in S and q is a ^ q,
interpreted as a nonnegative integer. The kth smallest xor distance is the kth smallest
element of {a ^ q : a in S}, with k starting at 1.

Return a list of integers: the answers to all query events, in the order they appear.

Input limits:
  - events has at most 120000 events.
  - At most 60000 events are insert/delete events and at most 60000 events are queries.
  - x and q are integers in [0, 255].
  - For every query, 1 <= k <= size(current multiset).
  - A solution must handle the largest inputs in about one second.

Worked example:
  events = [('insert', 1), ('insert', 2), ('insert', 3), ('query', 1, 0), ('query', 2, 1)]
  After the inserts, S = {1, 2, 3}.
  For q = 0, distances are {1, 2, 3}; the 1st smallest is 1.
  For q = 1, distances are {1 ^ 1, 2 ^ 1, 3 ^ 1} = {0, 3, 2}; sorted they are {0, 2, 3}; the 2nd smallest is 2.
  Return [1, 2].
'''

ENTRY = "online_xor_quantile_distance_query"

def brute(events):
    multiset = []
    answers = []
    for ev in events:
        if ev[0] == 'insert':
            multiset.append(ev[1])
        elif ev[0] == 'delete':
            multiset.remove(ev[1])
        elif ev[0] == 'query':
            k = ev[1]
            q = ev[2]
            distances = [a ^ q for a in multiset]
            distances.sort()
            answers.append(distances[k - 1])
    return answers

def gen_small(rng):
    cases = [
        [],
        [('insert', 0)],
        [('insert', 255), ('query', 1, 255)],
        [('insert', 5), ('insert', 5), ('query', 1, 0), ('query', 2, 0)],
        [('insert', 1), ('insert', 2), ('query', 1, 3), ('query', 2, 3)],
        [('insert', 7), ('delete', 7), ('insert', 7), ('query', 1, 7)],
        [('insert', 9), ('insert', 9), ('insert', 9), ('query', 3, 9)],
        [('insert', 0), ('insert', 255), ('query', 1, 255), ('query', 2, 255)],
        [('insert', 3), ('insert', 5), ('insert', 6), ('query', 2, 5)],
        [('insert', 4), ('delete', 4), ('insert', 4), ('query', 1, 4)],
        [('insert', 1), ('insert', 2), ('insert', 3), ('insert', 4), ('query', 2, 2)],
        [('insert', 255), ('insert', 0), ('query', 1, 0), ('query', 2, 0)],
    ]
    while len(cases) < 30:
        events = []
        multiset = []
        for _ in range(rng.randint(0, 12)):
            if not multiset or rng.random() < 0.6:
                x = rng.randint(0, 7)
                events.append(('insert', x))
                multiset.append(x)
            else:
                x = rng.choice(multiset)
                events.append(('delete', x))
                multiset.remove(x)
        for _ in range(rng.randint(0, 3)):
            if multiset:
                k = rng.randint(1, len(multiset))
                q = rng.randint(0, 7)
                events.append(('query', k, q))
        cases.append(events)
    return [(events,) for events in cases]

def gen_large(rng):
    cases = []
    for _ in range(3):
        events = []
        for _ in range(60000):
            events.append(('insert', rng.randint(0, 255)))
        for _ in range(60000):
            k = rng.randint(1, 60000)
            q = rng.randint(0, 255)
            events.append(('query', k, q))
        cases.append((events,))
    return cases
