SPEC = '''
offline_stabbing_rank_batch_with_deletes(intervals, events)

You are given initial weighted intervals and a chronological list of events.
Return a list with one answer per query event, in the order the query events occur.

Definitions:
- intervals is a list of (l, r, w). The interval covers integer points p with l <= p <= r. w is a positive integer weight.
- events is a list of tuples, applied in order. Each event is one of:
  - ('+', l, r, w): insert interval (l, r, w). Duplicate intervals are allowed.
  - ('-', l, r, w): remove one existing occurrence of interval (l, r, w). If no such occurrence exists, this event is a no-op.
  - ('q', p, k): query. Let W be the multiset of weights of all currently active intervals whose interval contains p. Return the kth largest weight in W, 1-based, or None if fewer than k active intervals contain p.
- The function returns a list of int or None, one value per ('q', p, k) event, in event order.

Rules:
- All endpoints and points are integers.
- Weights are positive integers.
- k is a positive integer.
- Intervals are inclusive at both endpoints.
- Deletion removes exactly one occurrence, not all equal intervals.
- Queries are answered after all earlier events have been applied.

Input size limits:
- len(intervals) <= 30_000
- len(events) <= 60_000
- 0 <= l <= r <= 50_000
- 1 <= w <= 2_000
- 1 <= k <= 30
- The solution must handle the largest inputs in about one second.

Worked example:
intervals = [(1, 10, 5), (3, 7, 9), (5, 20, 3)]
events = [('q', 5, 1), ('+', 5, 8, 7), ('q', 5, 2), ('-', 3, 7, 9), ('q', 5, 2)]
Answers:
- Initially at point 5: weights [5, 9, 3]; k=1 gives 9.
- After inserting (5, 8, 7): weights [5, 9, 3, 7]; k=2 gives 7.
- After deleting (3, 7, 9): weights [5, 3, 7]; k=2 gives 5.
Return [9, 7, 5].
'''

ENTRY = "offline_stabbing_rank_batch_with_deletes"

def brute(intervals, events):
    active = list(intervals)
    answers = []
    for ev in events:
        if ev[0] == '+':
            active.append(ev[1:])
        elif ev[0] == '-':
            target = ev[1:]
            for i, iv in enumerate(active):
                if iv == target:
                    active.pop(i)
                    break
        elif ev[0] == 'q':
            p, k = ev[1], ev[2]
            ws = [iv[2] for iv in active if iv[0] <= p <= iv[1]]
            if len(ws) < k:
                answers.append(None)
            else:
                ws.sort(reverse=True)
                answers.append(ws[k - 1])
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([], [('q', 5, 1)]),
        ([(2, 8, 4)], [('q', 5, 1)]),
        ([(2, 8, 4)], [('q', 5, 2)]),
        ([(1, 10, 7), (1, 10, 7)], [('q', 5, 2)]),
        ([(1, 10, 5), (2, 9, 5), (3, 8, 5)], [('q', 5, 3)]),
        ([(1, 10, 6), (2, 9, 6)], [('-', 1, 10, 6), ('q', 5, 1), ('q', 5, 2)]),
        ([(1, 10, 6)], [('-', 1, 10, 7), ('q', 5, 1)]),
        ([(1, 10, 6)], [('-', 1, 10, 6), ('+', 1, 10, 9), ('q', 5, 1)]),
        ([(3, 9, 4)], [('q', 3, 1), ('q', 2, 1)]),
        ([(3, 9, 4)], [('q', 9, 1), ('q', 10, 1)]),
        ([(0, 100, 10 ** 9)], [('q', 50, 1)]),
        ([(1, 10, 2), (2, 9, 3)], [('q', 5, 1)]),
        ([(1, 10, 2), (2, 9, 3)], [('q', 5, 2)]),
        ([(1, 10, 2)], [('q', 5, 2)]),
        ([(1, 5, 1)], [('+', 2, 4, 2), ('q', 3, 1), ('-', 2, 4, 2), ('q', 3, 1)]),
        ([(0, 20, 8)], [('q', 0, 1), ('q', 20, 1), ('q', 10, 1)]),
        ([(5, 5, 3)], [('q', 5, 1), ('q', 4, 1), ('q', 6, 1)]),
        ([(1, 3, 1), (2, 4, 2), (3, 5, 3)], [('q', 3, 3)]),
        ([(1, 10, 9), (1, 10, 1)], [('q', 5, 2)]),
        ([(1, 10, 5)], [('+', 1, 10, 5), ('+', 1, 10, 5), ('q', 5, 3)]),
        ([(1, 10, 5), (2, 9, 5)], [('-', 1, 10, 5), ('-', 1, 10, 5), ('q', 5, 1)]),
        ([(1, 10, 5)], [('-', 1, 10, 5), ('q', 5, 1)]),
        ([(1, 10, 5)], [('q', 5, 1), ('q', 5, 1), ('q', 5, 1)]),
        ([(1, 10, 5), (1, 10, 6), (1, 10, 7)], [('q', 5, 2)]),
    ]
    for _ in range(20):
        intervals = []
        for _ in range(rng.randint(0, 4)):
            l = rng.randint(0, 10)
            r = l + rng.randint(0, 10)
            w = rng.randint(1, 20)
            intervals.append((l, r, w))
        events = []
        for _ in range(rng.randint(0, 8)):
            t = rng.random()
            l = rng.randint(0, 10)
            r = l + rng.randint(0, 10)
            w = rng.randint(1, 20)
            if t < 0.35:
                events.append(('+', l, r, w))
            elif t < 0.6:
                events.append(('-', l, r, w))
            else:
                events.append(('q', rng.randint(0, 20), rng.randint(1, 4)))
        cases.append((intervals, events))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        intervals = []
        active = []
        for _ in range(30_000):
            l = rng.randint(0, 40_000)
            r = l + rng.randint(0, 10_000)
            w = rng.randint(1, 2_000)
            iv = (l, r, w)
            intervals.append(iv)
            active.append(iv)
        events = []
        for _ in range(60_000):
            t = rng.random()
            if t < 0.40:
                events.append(('q', rng.randint(0, 50_000), rng.randint(1, 30)))
            elif t < 0.70:
                l = rng.randint(0, 40_000)
                r = l + rng.randint(0, 10_000)
                w = rng.randint(1, 2_000)
                iv = (l, r, w)
                events.append(('+', l, r, w))
                active.append(iv)
            else:
                if active:
                    i = rng.randrange(len(active))
                    iv = active.pop(i)
                    events.append(('-', iv[0], iv[1], iv[2]))
                else:
                    l = rng.randint(0, 40_000)
                    r = l + rng.randint(0, 10_000)
                    w = rng.randint(1, 2_000)
                    events.append(('+', l, r, w))
                    active.append((l, r, w))
        cases.append((intervals, events))
    return cases
