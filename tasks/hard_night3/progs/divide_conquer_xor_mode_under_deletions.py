SPEC = '''
divide_conquer_xor_mode_under_deletions(initial, events)

You are given an initial bit array `initial`. `events` is a list of events applied in order. Each event is a tuple:
- ("ins", pos, bit): insert `bit` at 0-based position `pos` in the current array, where 0 <= pos <= current length.
- ("del", pos): delete the current element at 0-based position `pos`.
- ("set", pos, bit): set the current element at `pos` to `bit`.
- ("query", l, r): ask for the mode bit of the current array over inclusive indices [l, r].

Return a list containing exactly one answer for each query event, in the order the query events appear. For a query, let `ones` be the number of 1s and `zeros` the number of 0s in current[l:r+1]. Return 1 if `ones > zeros`, return 0 if `zeros > ones`, and return -1 if `ones == zeros`.

All bits are 0 or 1. Indices are 0-based. All operations are valid for the current array.

Limits: len(initial) <= 60000; len(events) <= 60000; the number of query events is at most 30000; the current array length never exceeds 120000. A solution must handle the largest inputs in about one second.

Worked example:
initial = [0, 1, 1, 0]
events = [("query", 0, 3), ("ins", 4, 0), ("query", 0, 4), ("set", 0, 1), ("query", 0, 4)]
returns [-1, 0, 1]
'''

ENTRY = "divide_conquer_xor_mode_under_deletions"

def brute(initial, events):
    a = list(initial)
    answers = []
    for ev in events:
        op = ev[0]
        if op == "ins":
            _, pos, bit = ev
            a.insert(pos, bit)
        elif op == "del":
            _, pos = ev
            del a[pos]
        elif op == "set":
            _, pos, bit = ev
            a[pos] = bit
        elif op == "query":
            _, l, r = ev
            ones = sum(a[l:r + 1])
            zeros = (r - l + 1) - ones
            if ones > zeros:
                answers.append(1)
            elif zeros > ones:
                answers.append(0)
            else:
                answers.append(-1)
        else:
            raise ValueError("unknown event")
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([0], []),
        ([1], [("query", 0, 0)]),
        ([0], [("query", 0, 0)]),
        ([0, 1], [("query", 0, 1)]),
        ([1, 1, 0], [("query", 0, 2)]),
        ([0, 0, 1], [("query", 0, 2)]),
        ([1, 0, 1, 0], [("query", 0, 3)]),
        ([1, 1, 1, 0], [("query", 0, 3)]),
        ([0, 0, 0, 1], [("query", 0, 3)]),
        ([0], [("ins", 1, 1), ("query", 0, 1)]),
        ([0], [("ins", 0, 1), ("query", 0, 1)]),
        ([1, 0], [("del", 0), ("query", 0, 0)]),
        ([1, 0], [("del", 1), ("query", 0, 0)]),
        ([0, 1], [("set", 0, 1), ("query", 0, 1)]),
        ([1, 0], [("set", 0, 0), ("query", 0, 1)]),
        ([0, 0, 1, 1], [("query", 0, 1), ("query", 2, 3)]),
        ([1, 1, 0, 0], [("query", 0, 1), ("query", 2, 3)]),
        ([0, 1, 0, 1, 0], [("query", 0, 4)]),
        ([1, 0, 1, 0, 1], [("query", 0, 4)]),
        ([0, 1, 0, 1, 1], [("query", 0, 4)]),
        ([1, 0, 1, 0, 0], [("query", 0, 4)]),
        ([0, 0, 0, 0, 0, 1], [("query", 0, 5)]),
        ([1, 1, 1, 1, 1, 0], [("query", 0, 5)]),
        ([0, 1, 0, 1, 0, 1], [("query", 0, 5)]),
        ([1, 0, 1, 0, 1, 0], [("query", 0, 5)]),
        ([0, 1, 1, 0, 1], [("query", 0, 4)]),
        ([1, 0, 0, 1, 0], [("query", 0, 4)]),
        ([0, 0, 1, 1, 1, 0, 0], [("query", 0, 6)]),
        ([1, 1, 0, 0, 1, 1, 0], [("query", 0, 6)]),
        ([0, 1], [("ins", 1, 0), ("query", 0, 2)]),
        ([0, 1], [("ins", 1, 1), ("query", 0, 2)]),
        ([0, 1, 0], [("del", 1), ("query", 0, 1)]),
        ([1, 0, 1], [("del", 1), ("query", 0, 1)]),
        ([0, 1, 0, 1], [("set", 1, 0), ("query", 0, 3)]),
    ]
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 60000
        initial = [rng.randint(0, 1) for _ in range(n)]
        a = list(initial)
        events = []
        for _ in range(60000):
            r = rng.random()
            if r < 0.25:
                pos = len(a)
                bit = rng.randint(0, 1)
                a.append(bit)
                events.append(("ins", pos, bit))
            elif r < 0.40:
                if len(a) > 1:
                    pos = len(a) - 1
                    events.append(("del", pos))
                    a.pop()
                else:
                    bit = rng.randint(0, 1)
                    a[0] = bit
                    events.append(("set", 0, bit))
            elif r < 0.50:
                pos = rng.randrange(len(a))
                bit = rng.randint(0, 1)
                a[pos] = bit
                events.append(("set", pos, bit))
            else:
                l = rng.randrange(len(a))
                rr = rng.randrange(len(a))
                if l > rr:
                    l, rr = rr, l
                events.append(("query", l, rr))
        cases.append((initial, events))
    return cases
