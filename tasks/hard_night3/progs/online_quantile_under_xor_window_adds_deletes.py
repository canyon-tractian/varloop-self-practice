SPEC = '''
online_quantile_under_xor_window_adds_deletes(ops, k, window_size)

ops is a list of operations, each a tuple (op, value), where op is "add" or "delete".
value is a machine-bit integer with 0 <= value < 2**32.
k is an integer >= 1. window_size is an integer >= 1.

Maintain a count for every value. The xor-window contains exactly the values whose
count is odd. For "add", increment the count by 1; if that would make the number of
odd-count values larger than window_size, the add is rejected and the count is left
unchanged. For "delete", decrement the count by 1 if it is positive; otherwise the
delete is ignored.

After every operation, return the kth smallest value in the xor-window, using
1-based indexing, or None if fewer than k odd-count values are present.

Return a list of the same length as ops, one element per operation. Each element is
either an int or None.

Input limits: len(ops) <= 10000, window_size <= 10000, values are 32-bit, and k >= 1.
The solution must handle the largest sizes in about a second.

Worked example:
ops = [("add", 5), ("add", 9), ("delete", 5), ("add", 3)]
k = 1
window_size = 2
Returns [5, 5, 9, 3].
'''

ENTRY = "online_quantile_under_xor_window_adds_deletes"

def brute(ops, k, window_size):
    counts = {}
    answers = []
    for op, value in ops:
        if op == "add":
            old = counts.get(value, 0)
            new = old + 1
            old_odd = old % 2 == 1
            new_odd = new % 2 == 1
            if new_odd and not old_odd:
                odd_count = sum(1 for c in counts.values() if c % 2 == 1)
                if odd_count + 1 > window_size:
                    odd_values = sorted(v for v, c in counts.items() if c % 2 == 1)
                    answers.append(odd_values[k - 1] if len(odd_values) >= k else None)
                    continue
            counts[value] = new
        elif op == "delete":
            old = counts.get(value, 0)
            if old > 0:
                new = old - 1
                if new == 0:
                    del counts[value]
                else:
                    counts[value] = new
        odd_values = sorted(v for v, c in counts.items() if c % 2 == 1)
        answers.append(odd_values[k - 1] if len(odd_values) >= k else None)
    return answers

def gen_small(rng):
    return [
        ([], 1, 1),
        ([("add", 0)], 1, 1),
        ([("add", 0)], 2, 1),
        ([("add", 5)], 1, 1),
        ([("add", 5), ("add", 5)], 1, 1),
        ([("add", 5), ("delete", 5)], 1, 1),
        ([("add", 5), ("add", 5), ("add", 5)], 1, 1),
        ([("add", 7), ("add", 3), ("add", 9)], 2, 3),
        ([("add", 7), ("add", 3), ("add", 9)], 3, 3),
        ([("add", 7), ("add", 3), ("add", 9)], 4, 3),
        ([("add", 0), ("add", 2**32 - 1)], 1, 2),
        ([("add", 0), ("add", 2**32 - 1)], 2, 2),
        ([("add", 5), ("add", 5), ("add", 5), ("add", 5)], 1, 1),
        ([("add", 1), ("delete", 2)], 1, 1),
        ([("delete", 1)], 1, 1),
        ([("add", 10), ("add", 20), ("add", 30)], 2, 2),
        ([("add", 10), ("add", 20), ("delete", 10), ("add", 30)], 2, 2),
        ([("add", 5), ("add", 5), ("add", 7)], 1, 2),
        ([("add", 5), ("add", 7), ("delete", 5), ("delete", 7)], 1, 2),
        ([("add", 100), ("add", 100), ("add", 200)], 1, 2),
        ([("add", 1), ("add", 2), ("add", 3), ("delete", 2)], 2, 3),
        ([("add", 8), ("add", 4), ("add", 6)], 2, 3),
        ([("add", 2**32 - 1), ("add", 0)], 2, 2),
        ([("add", 5), ("add", 5), ("delete", 5)], 1, 1),
        ([("add", 5), ("delete", 5), ("add", 5)], 1, 1),
        ([("add", 9), ("add", 9), ("add", 9), ("add", 9), ("add", 9)], 1, 1),
        ([("add", 1), ("add", 2), ("add", 3), ("add", 4)], 3, 2),
        ([("add", 1), ("add", 2), ("delete", 1), ("add", 3), ("add", 4)], 2, 2),
        ([("add", 5), ("add", 5), ("add", 5), ("delete", 5)], 1, 1),
        ([("add", 7), ("add", 7), ("add", 7), ("add", 7), ("add", 7), ("add", 7)], 1, 1),
    ]

def gen_large(rng):
    result = []
    for _ in range(3):
        window_size = 10000
        k = 5000
        ops = []
        for _ in range(10000):
            if rng.random() < 0.6:
                ops.append(("add", rng.randint(0, 2**32 - 1)))
            else:
                ops.append(("delete", rng.randint(0, 2**32 - 1)))
        result.append((ops, k, window_size))
    return result
