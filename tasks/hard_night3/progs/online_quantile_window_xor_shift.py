import random
import math

SPEC = '''
online_quantile_window_xor_shift(ops, capacity, quantile)

Maintain exact weighted quantile answers for a sliding buffer under insert/delete operations with xor-shift keys and stable ranks.

Definitions:
- value is a nonnegative integer.
- xor-shift key: key(value) = (value ^ (value >> 13) ^ (value << 7)) & 0xFFFFFFFF.
- Every inserted item gets a stable sequence number seq starting from 0 in insertion order.
- Stable rank order is by (key(value), seq).
- Weighted quantile at `quantile` percent: let W be the total weight of items currently in the window. Let threshold = ceil(quantile * W / 100). Return the smallest key K such that the sum of weights of items with key <= K is at least threshold. If the window is empty, return None.
- `ops` is a list of operations:
  - ("insert", value, weight): append a new item with the next seq. If the window size exceeds `capacity`, remove the oldest item by seq.
  - ("delete", value): remove one item with the given value, choosing the oldest seq among matching items. If no item matches, do nothing.
- After every operation, append the current weighted quantile answer to the output list.
- Return the list of answers, one per operation.

Limits:
- 1 <= capacity <= 2000
- 0 <= len(ops) <= 30000
- 0 <= value <= 10**9
- 1 <= weight <= 1000
- 0 <= quantile <= 100
- The solution must handle the largest sizes in about a second.

Worked example:
online_quantile_window_xor_shift([("insert", 5, 2), ("insert", 9, 1)], 2, 50)
returns [645, 645].
'''

ENTRY = "online_quantile_window_xor_shift"


def brute(ops, capacity, quantile):
    items = []  # list of [seq, value, weight, key]
    seq = 0
    out = []
    for op in ops:
        if op[0] == "insert":
            _, value, weight = op
            key = (value ^ (value >> 13) ^ (value << 7)) & 0xFFFFFFFF
            items.append([seq, value, weight, key])
            seq += 1
            if len(items) > capacity:
                items.pop(0)
        elif op[0] == "delete":
            _, value = op
            for i, item in enumerate(items):
                if item[1] == value:
                    del items[i]
                    break
        else:
            raise ValueError("unknown op")
        if not items:
            out.append(None)
            continue
        ordered = sorted(items, key=lambda x: (x[3], x[0]))
        total = sum(item[2] for item in ordered)
        threshold = math.ceil(quantile * total / 100)
        acc = 0
        answer = None
        for item in ordered:
            acc += item[2]
            if acc >= threshold:
                answer = item[3]
                break
        out.append(answer)
    return out


def gen_small(rng):
    cases = [
        ([], 3, 50),
        ([("insert", 5, 2)], 2, 50),
        ([("insert", 5, 2)], 2, 0),
        ([("insert", 5, 2)], 2, 100),
        ([("insert", 5, 1), ("insert", 5, 1)], 2, 50),
        ([("insert", 1, 1), ("insert", 2, 1)], 2, 50),
        ([("insert", 1, 1), ("insert", 2, 1)], 1, 50),
        ([("insert", 5, 1), ("delete", 5)], 2, 50),
        ([("insert", 5, 1), ("delete", 6)], 2, 50),
        ([("insert", 7, 3), ("insert", 7, 4)], 2, 50),
        ([("insert", 3, 2), ("insert", 4, 2), ("insert", 5, 2)], 3, 25),
        ([("insert", 3, 2), ("insert", 4, 2), ("insert", 5, 2)], 3, 75),
        ([("insert", 0, 1)], 1, 50),
        ([("insert", 10**9, 1)], 1, 50),
        ([("insert", 9, 5), ("insert", 9, 5), ("delete", 9)], 3, 50),
        ([("insert", 2, 1), ("insert", 2, 1), ("insert", 2, 1)], 2, 50),
        ([("insert", 11, 1), ("insert", 12, 1), ("delete", 11)], 2, 50),
        ([("insert", 20, 2), ("insert", 30, 1), ("insert", 40, 3)], 2, 50),
        ([("insert", 8, 1), ("insert", 8, 1), ("insert", 8, 1)], 3, 100),
        ([("insert", 6, 1), ("insert", 6, 1), ("insert", 6, 1)], 3, 0),
    ]
    while len(cases) < 25:
        ops = []
        for _ in range(rng.randint(0, 6)):
            if rng.random() < 0.7:
                ops.append(("insert", rng.randint(0, 20), rng.randint(1, 5)))
            else:
                ops.append(("delete", rng.randint(0, 20)))
        cases.append((ops, rng.randint(1, 4), rng.choice([0, 25, 50, 75, 100])))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        ops = []
        for _ in range(25000):
            if rng.random() < 0.75:
                ops.append(("insert", rng.randint(0, 10**9), rng.randint(1, 1000)))
            else:
                ops.append(("delete", rng.randint(0, 10**9)))
        cases.append((ops, 2000, rng.choice([0, 25, 50, 75, 100])))
    return cases
