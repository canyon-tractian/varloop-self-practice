SPEC = '''dynamic_mode_quantile_batch(events)

events is a list of dicts. Each dict has a "type" field and may have "value" and/or "q".

Operations:
- {"type": "insert", "value": v}: add one occurrence of integer v to the multiset.
- {"type": "delete", "value": v}: remove one occurrence of v if present; otherwise do nothing.
- {"type": "rank", "value": v}: answer with the number of elements strictly less than v.
- {"type": "mode"}: answer with the smallest value that has maximum frequency, or None if the multiset is empty.
- {"type": "quantile", "q": q}: q is a float in [0, 1]. Let n be the current size. Let p = max(1, ceil(q * n)), clamped to n. Answer with the p-th smallest element (1-based), or None if empty.

Return a list of answers for query events, in the order they appear. Insert and delete events produce no answer.

Limits: len(events) <= 120000; values are integers in [1, 10**9]; q in [0, 1]. A good solution must handle the largest inputs in about one second.

Worked example:
events = [
  {"type": "insert", "value": 5},
  {"type": "insert", "value": 5},
  {"type": "insert", "value": 7},
  {"type": "delete", "value": 5},
  {"type": "mode"},
  {"type": "rank", "value": 7},
  {"type": "quantile", "q": 0.5}
]
After the operations the multiset is {5: 1, 7: 1}. mode is 5 (tie broken by smallest value). rank(7) is 1 (only value 5 is strictly less than 7). quantile(0.5) with n=2 has p=1, so it is 5. Return [5, 1, 5].
'''

ENTRY = "dynamic_mode_quantile_batch"

def brute(events):
    import math
    freq = {}
    answers = []
    for ev in events:
        t = ev["type"]
        if t == "insert":
            v = ev["value"]
            freq[v] = freq.get(v, 0) + 1
        elif t == "delete":
            v = ev["value"]
            if freq.get(v, 0) > 0:
                freq[v] -= 1
                if freq[v] == 0:
                    del freq[v]
        elif t == "rank":
            v = ev["value"]
            answers.append(sum(c for x, c in freq.items() if x < v))
        elif t == "mode":
            if not freq:
                answers.append(None)
            else:
                m = max(freq.values())
                answers.append(min(x for x, c in freq.items() if c == m))
        elif t == "quantile":
            if not freq:
                answers.append(None)
            else:
                arr = []
                for x, c in freq.items():
                    arr.extend([x] * c)
                arr.sort()
                n = len(arr)
                p = math.ceil(ev["q"] * n)
                if p < 1:
                    p = 1
                if p > n:
                    p = n
                answers.append(arr[p - 1])
        else:
            raise ValueError("unknown event type")
    return answers

def gen_small(rng):
    cases = [
        [],
        [{"type": "insert", "value": 5}],
        [{"type": "insert", "value": 5}, {"type": "mode"}],
        [{"type": "insert", "value": 5}, {"type": "insert", "value": 7}, {"type": "mode"}],
        [{"type": "insert", "value": 5}, {"type": "insert", "value": 5}, {"type": "insert", "value": 7}, {"type": "mode"}],
        [{"type": "insert", "value": 5}, {"type": "insert", "value": 7}, {"type": "insert", "value": 7}, {"type": "mode"}],
        [{"type": "insert", "value": 5}, {"type": "delete", "value": 5}, {"type": "mode"}],
        [{"type": "delete", "value": 9}],
        [{"type": "insert", "value": 5}, {"type": "rank", "value": 5}],
        [{"type": "insert", "value": 5}, {"type": "insert", "value": 7}, {"type": "rank", "value": 7}],
        [{"type": "insert", "value": 5}, {"type": "insert", "value": 7}, {"type": "quantile", "q": 0.5}],
        [{"type": "insert", "value": 5}, {"type": "insert", "value": 7}, {"type": "quantile", "q": 1.0}],
        [{"type": "insert", "value": 5}, {"type": "insert", "value": 5}, {"type": "insert", "value": 7}, {"type": "quantile", "q": 0.5}],
        [{"type": "insert", "value": 5}, {"type": "insert", "value": 5}, {"type": "insert", "value": 7}, {"type": "quantile", "q": 0.75}],
        [{"type": "insert", "value": 5}, {"type": "insert", "value": 5}, {"type": "insert", "value": 7}, {"type": "quantile", "q": 0.0}],
        [{"type": "insert", "value": 5}, {"type": "insert", "value": 5}, {"type": "insert", "value": 7}, {"type": "rank", "value": 6}],
        [{"type": "insert", "value": 5}, {"type": "insert", "value": 7}, {"type": "insert", "value": 9}, {"type": "mode"}],
        [{"type": "insert", "value": 5}, {"type": "insert", "value": 5}, {"type": "insert", "value": 7}, {"type": "insert", "value": 7}, {"type": "insert", "value": 9}, {"type": "mode"}],
        [{"type": "insert", "value": 5}, {"type": "insert", "value": 5}, {"type": "insert", "value": 7}, {"type": "insert", "value": 7}, {"type": "insert", "value": 9}, {"type": "insert", "value": 9}, {"type": "mode"}],
        [{"type": "insert", "value": 5}, {"type": "insert", "value": 5}, {"type": "insert", "value": 7}, {"type": "insert", "value": 7}, {"type": "insert", "value": 9}, {"type": "insert", "value": 9}, {"type": "quantile", "q": 0.5}],
        [{"type": "insert", "value": 1}, {"type": "insert", "value": 2}, {"type": "insert", "value": 3}, {"type": "insert", "value": 4}, {"type": "quantile", "q": 0.25}],
        [{"type": "insert", "value": 1}, {"type": "insert", "value": 2}, {"type": "insert", "value": 3}, {"type": "insert", "value": 4}, {"type": "quantile", "q": 0.5}],
        [{"type": "insert", "value": 1}, {"type": "insert", "value": 2}, {"type": "insert", "value": 3}, {"type": "insert", "value": 4}, {"type": "quantile", "q": 0.75}],
        [{"type": "insert", "value": 1}, {"type": "insert", "value": 2}, {"type": "insert", "value": 3}, {"type": "insert", "value": 4}, {"type": "quantile", "q": 1.0}],
        [{"type": "insert", "value": 10}, {"type": "insert", "value": 20}, {"type": "insert", "value": 30}, {"type": "rank", "value": 25}],
    ]
    while len(cases) < 30:
        n = rng.randint(0, 12)
        events = []
        freq = {}
        for _ in range(n):
            r = rng.random()
            if r < 0.45:
                v = rng.randint(1, 8)
                events.append({"type": "insert", "value": v})
                freq[v] = freq.get(v, 0) + 1
            elif r < 0.65:
                if freq:
                    v = rng.choice(list(freq))
                    events.append({"type": "delete", "value": v})
                    freq[v] -= 1
                    if freq[v] == 0:
                        del freq[v]
                else:
                    v = rng.randint(1, 8)
                    events.append({"type": "insert", "value": v})
                    freq[v] = freq.get(v, 0) + 1
            elif r < 0.8:
                events.append({"type": "rank", "value": rng.randint(1, 10)})
            elif r < 0.9:
                events.append({"type": "mode"})
            else:
                events.append({"type": "quantile", "q": rng.choice([0.0, 0.25, 0.5, 0.75, 1.0])})
        cases.append(events)
    return [(ev,) for ev in cases]

def gen_large(rng):
    cases = []
    for _ in range(3):
        events = []
        freq = {}
        for _ in range(120000):
            r = rng.random()
            if r < 0.55:
                v = rng.randint(1, 3000)
                events.append({"type": "insert", "value": v})
                freq[v] = freq.get(v, 0) + 1
            elif r < 0.75:
                if freq:
                    v = rng.choice(list(freq))
                    events.append({"type": "delete", "value": v})
                    freq[v] -= 1
                    if freq[v] == 0:
                        del freq[v]
                else:
                    v = rng.randint(1, 3000)
                    events.append({"type": "insert", "value": v})
                    freq[v] = freq.get(v, 0) + 1
            else:
                qr = rng.random()
                if qr < 0.35:
                    events.append({"type": "rank", "value": rng.randint(1, 3000)})
                elif qr < 0.65:
                    events.append({"type": "mode"})
                else:
                    events.append({"type": "quantile", "q": rng.choice([0.0, 0.25, 0.5, 0.75, 1.0])})
        cases.append((events,))
    return cases
