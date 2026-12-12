SPEC = '''
rollback_union_find_range_order_reachability(n, events)

You are given an undirected graph on n nodes numbered 0 through n-1 and a list of events processed in nondecreasing time order. Each event is a tuple:

- ('add', t, u, v, r): at integer time t, add an undirected edge between u and v. The edge is available during integer times s with t <= s <= r, inclusive.
- ('query', t, u, v): at integer time t, ask whether u and v are connected by a path whose every edge is available at time t.

At each integer time t, all 'add' events with that time are processed before all 'query' events with that time. Within the same event type, the listed order does not matter. Edges are added only when their add event occurs and expire after their r time.

Return a list of booleans, one for each 'query' event in the order the queries appear in the input list.

Input size limits:
- 1 <= n <= 200000
- 0 <= len(events) <= 200000
- event times t are integers from 0 to 1000000
- for an add event, t <= r <= 1000000
- u and v are integers from 0 to n-1
- there are at most 100000 query events
- the input is valid: times are nondecreasing in the events list and r >= t for every add event
- a correct solution must handle the largest sizes in about one second

Worked example:
n = 4
events = [
    ('add', 0, 0, 1, 5),
    ('query', 0, 0, 2),
    ('add', 2, 1, 2, 3),
    ('query', 2, 0, 2),
    ('query', 2, 1, 1),
    ('query', 4, 0, 2),
]
Return [False, True, True, False].
'''

ENTRY = "rollback_union_find_range_order_reachability"

def brute(n, events):
    adds = []
    for ev in events:
        if ev[0] == 'add':
            adds.append(ev)

    answers = []
    for ev in events:
        if ev[0] != 'query':
            continue
        _, t, u, v = ev
        if u == v:
            answers.append(True)
            continue

        adj = [[] for _ in range(n)]
        for a in adds:
            _, at, x, y, r = a
            if at <= t and r >= t:
                adj[x].append(y)
                adj[y].append(x)

        seen = [False] * n
        stack = [u]
        seen[u] = True
        while stack:
            x = stack.pop()
            if x == v:
                break
            for y in adj[x]:
                if not seen[y]:
                    seen[y] = True
                    stack.append(y)
        answers.append(seen[v])
    return answers

def gen_small(rng):
    cases = [
        (1, []),
        (1, [('query', 0, 0, 0)]),
        (2, [('query', 0, 0, 1)]),
        (2, [('add', 0, 0, 1, 0), ('query', 0, 0, 1)]),
        (2, [('add', 0, 0, 1, 0), ('query', 1, 0, 1)]),
        (2, [('add', 0, 0, 1, 1), ('query', 1, 0, 1)]),
        (3, [('add', 0, 0, 1, 10), ('add', 1, 1, 2, 1), ('query', 1, 0, 2)]),
        (3, [('add', 0, 0, 1, 10), ('add', 2, 1, 2, 3), ('query', 1, 0, 2)]),
        (3, [('add', 0, 0, 1, 10), ('add', 2, 1, 2, 3), ('query', 2, 0, 2), ('query', 4, 0, 2)]),
        (4, [('add', 0, 0, 1, 5), ('query', 0, 0, 2), ('add', 2, 1, 2, 3), ('query', 2, 0, 2), ('query', 2, 1, 1), ('query', 4, 0, 2)]),
        (3, [('add', 0, 0, 1, 5), ('add', 0, 1, 2, 5), ('query', 0, 0, 2)]),
        (3, [('add', 0, 0, 1, 2), ('add', 1, 1, 2, 4), ('query', 0, 0, 2), ('query', 1, 0, 2), ('query', 2, 0, 2), ('query', 3, 0, 2)]),
        (4, [('add', 0, 0, 1, 1), ('add', 1, 1, 2, 2), ('add', 2, 2, 3, 3), ('query', 0, 0, 3), ('query', 1, 0, 3), ('query', 2, 0, 3), ('query', 3, 0, 3)]),
        (4, [('add', 0, 0, 1, 9), ('add', 0, 2, 3, 9), ('query', 0, 0, 3)]),
        (2, [('add', 5, 0, 1, 5), ('query', 4, 0, 1), ('query', 5, 0, 1), ('query', 6, 0, 1)]),
    ]

    for _ in range(15):
        n = rng.randint(1, 4)
        m = rng.randint(0, 8)
        events = []
        for _ in range(m):
            t = rng.randint(0, 3)
            if rng.random() < 0.55:
                u = rng.randint(0, n - 1)
                v = rng.randint(0, n - 1)
                r = rng.randint(t, 4)
                events.append(('add', t, u, v, r))
            else:
                u = rng.randint(0, n - 1)
                v = rng.randint(0, n - 1)
                events.append(('query', t, u, v))
        events.sort(key=lambda ev: ev[1])
        cases.append((n, events))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        m = 200000
        events = []
        for i in range(m):
            t = rng.randint(0, 50000)
            if i % 2 == 0:
                u = rng.randint(0, n - 1)
                v = rng.randint(0, n - 1)
                r = t + rng.randint(0, 5000)
                events.append(('add', t, u, v, r))
            else:
                u = rng.randint(0, n - 1)
                v = rng.randint(0, n - 1)
                events.append(('query', t, u, v))
        events.sort(key=lambda ev: ev[1])
        cases.append((n, events))
    return cases
