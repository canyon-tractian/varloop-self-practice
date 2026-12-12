import collections

SPEC = '''
sliding_xor_quantile_under_eviction(values, window_size, quantile_a, quantile_b, operations)

Initial window: the first min(len(values), window_size) elements of values, in order.
window_size is a positive integer.
quantile_a and quantile_b are integers.
operations is a list of tuples. Each operation is either:
  ('append', x): append integer x at the right edge; if the window then has more than window_size elements, evict the leftmost element.
  ('delete', position): remove the element at 0-based position from the current window; elements to the right shift left.
After every operation, count how many current window elements are strictly below quantile_a and how many are strictly below quantile_b.
Return a list of tuples (count_below_a, count_below_b), one per operation, in operation order.
Ties do not count as below.
Input limits: len(values) up to 200000, window_size up to 10000, len(operations) up to 200000, and all integers up to 10^9 in absolute value. The solution must handle the largest sizes in about a second.
Worked example:
values = [5, 1, 9, 3]
window_size = 3
quantile_a = 5
quantile_b = 7
operations = [('append', 2), ('delete', 0)]
Initial window = [5, 1, 9].
After ('append', 2): window = [1, 9, 2], counts = (2, 2).
After ('delete', 0): window = [9, 2], counts = (1, 1).
Return [(2, 2), (1, 1)].
'''

ENTRY = "sliding_xor_quantile_under_eviction"

def brute(values, window_size, quantile_a, quantile_b, operations):
    window = list(values[:window_size])
    results = []
    for op in operations:
        if op[0] == 'append':
            window.append(op[1])
            if len(window) > window_size:
                window.pop(0)
        elif op[0] == 'delete':
            window.pop(op[1])
        else:
            raise ValueError("unknown operation")
        results.append((
            sum(1 for v in window if v < quantile_a),
            sum(1 for v in window if v < quantile_b),
        ))
    return results

def gen_small(rng):
    tuples = [
        ([], 1, 0, 0, []),
        ([7], 5, 7, 8, [('append', 3)]),
        ([7], 1, 7, 8, [('append', 3)]),
        ([5, 5, 5], 3, 5, 6, [('delete', 0)]),
        ([10 ** 9, -10 ** 9], 2, 0, 10 ** 9, [('append', -10 ** 9)]),
        ([1, 2, 3, 4], 2, 2, 4, [('append', 5), ('delete', 1)]),
        ([9], 3, 10, 8, [('delete', 0)]),
        ([3, 1, 2], 3, 2, 2, [('append', 4), ('append', 5)]),
        ([-5, -1, 0], 2, -1, 0, [('delete', 0), ('append', -10)]),
        ([100], 1, 100, 99, [('append', 100)]),
        ([2, 2, 2, 2], 4, 2, 3, [('delete', 2)]),
        ([0], 1, 0, 0, [('append', 0)]),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 6)
        w = rng.randint(1, 4)
        values = [rng.randint(-5, 10) for _ in range(n)]
        qa = rng.randint(-5, 10)
        qb = rng.randint(-5, 10)
        ops = []
        window = list(values[:w])
        for _ in range(rng.randint(0, 5)):
            if window and rng.random() < 0.45:
                pos = rng.randrange(len(window))
                ops.append(('delete', pos))
                window.pop(pos)
            else:
                x = rng.randint(-5, 10)
                ops.append(('append', x))
                window.append(x)
                if len(window) > w:
                    window.pop(0)
        tuples.append((values, w, qa, qb, ops))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 200000
        w = 10000
        values = [rng.randint(-10 ** 9, 10 ** 9) for _ in range(n)]
        qa = rng.randint(-10 ** 9, 10 ** 9)
        qb = rng.randint(-10 ** 9, 10 ** 9)
        ops = []
        window = collections.deque(values[:w])
        for _ in range(200000):
            if window and rng.random() < 0.45:
                pos = rng.randrange(len(window))
                ops.append(('delete', pos))
                window.remove(window[pos])
            else:
                x = rng.randint(-10 ** 9, 10 ** 9)
                ops.append(('append', x))
                window.append(x)
                if len(window) > w:
                    window.popleft()
        tuples.append((values, w, qa, qb, ops))
    return tuples
