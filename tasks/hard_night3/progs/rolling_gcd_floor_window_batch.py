import math

SPEC = '''
rolling_gcd_floor_window_batch(values, window, ops, queries)

values: list of positive integers, length n.
window: positive integer w.
ops: list of operations applied in order to a deque-like list. Each op is one of:
  ('insert_left', value)  -- insert positive integer value at the left end
  ('insert_right', value) -- insert positive integer value at the right end
  ('delete_left',)        -- remove the leftmost element
  ('delete_right',)       -- remove the rightmost element
Delete operations are only applied when the list is nonempty.
After all operations, let A be the final list. For every start index i with
0 <= i <= len(A) - w, define g(i) = gcd(A[i], A[i+1], ..., A[i+w-1]).
queries: list of triples (left, right, threshold), where
0 <= left <= right <= len(A) - w and threshold is a positive integer.
Return a list of integers, one per query: for query (left, right, threshold),
return the number of start indices i in [left, right] such that g(i) < threshold.
Return only the list of integers.

Limits: n <= 200000, w <= 16, len(ops) <= 80000, len(queries) <= 50000,
values <= 10^9, threshold <= 10^9. The solution must handle the largest
sizes in about a second.

Worked example:
rolling_gcd_floor_window_batch([2, 4, 6], 2, [('insert_right', 8)], [(0, 2, 3)])
After the operation A = [2, 4, 6, 8]. The window gcds are
gcd(2, 4) = 2, gcd(4, 6) = 2, gcd(6, 8) = 2. All three are below 3, so the
return value is [3].
'''

ENTRY = "rolling_gcd_floor_window_batch"

def brute(values, window, ops, queries):
    arr = list(values)
    for op in ops:
        kind = op[0]
        if kind == 'insert_left':
            arr.insert(0, op[1])
        elif kind == 'insert_right':
            arr.append(op[1])
        elif kind == 'delete_left':
            arr.pop(0)
        elif kind == 'delete_right':
            arr.pop()
        else:
            raise ValueError('unknown op')

    n = len(arr)
    g = []
    for i in range(0, n - window + 1):
        x = arr[i]
        for j in range(i + 1, i + window):
            x = math.gcd(x, arr[j])
        g.append(x)

    out = []
    for left, right, threshold in queries:
        count = 0
        for i in range(left, right + 1):
            if g[i] < threshold:
                count += 1
        out.append(count)
    return out

def gen_small(rng):
    cases = [
        ([], 1, [], []),
        ([5], 1, [], [(0, 0, 6)]),
        ([5], 1, [], [(0, 0, 5)]),
        ([2, 4], 2, [], [(0, 0, 3)]),
        ([2, 4], 2, [], [(0, 0, 2)]),
        ([6, 9, 15], 2, [], [(0, 1, 5)]),
        ([1, 2, 3, 4], 2, [], [(0, 2, 2)]),
        ([1, 2, 3], 2, [('insert_right', 4)], [(0, 2, 2)]),
        ([1, 2, 3], 2, [('delete_left',)], [(0, 1, 2)]),
        ([2, 3], 2, [('insert_left', 1)], [(0, 1, 2)]),
        ([1, 2, 3], 2, [('delete_right',)], [(0, 1, 2)]),
        ([3, 1, 2], 1, [], [(0, 2, 2)]),
        ([1, 2], 1, [], [(0, 1, 1)]),
        ([1, 2], 1, [], [(0, 1, 100)]),
        ([4, 6], 2, [], [(0, 0, 2)]),
        ([4, 6], 2, [], [(0, 0, 3)]),
        ([7, 8, 9], 3, [], [(0, 0, 10)]),
        ([7, 8, 9], 3, [], [(0, 0, 1)]),
        ([2, 4, 8], 3, [], [(0, 0, 4)]),
        ([2, 4, 8], 3, [], [(0, 0, 2)]),
        ([5, 10, 15, 20], 2, [('insert_left', 30)], [(0, 3, 6)]),
        ([2, 3, 5, 7], 2, [('delete_right',)], [(0, 1, 3)]),
        ([9, 6, 4], 2, [('insert_right', 2)], [(0, 2, 4)]),
        ([1, 1, 1], 2, [], [(0, 1, 2)]),
        ([2, 2, 2], 2, [], [(0, 1, 2)]),
    ]

    for _ in range(40):
        n = rng.randint(0, 7)
        values = [rng.randint(1, 12) for _ in range(n)]
        w = rng.randint(1, 4)
        ops = []
        length = n
        for _ in range(rng.randint(0, 5)):
            if length == 0:
                ops.append(('insert_right', rng.randint(1, 12)))
                length += 1
                continue
            choice = rng.random()
            if choice < 0.35:
                ops.append(('insert_left', rng.randint(1, 12)))
                length += 1
            elif choice < 0.70:
                ops.append(('insert_right', rng.randint(1, 12)))
                length += 1
            elif choice < 0.85:
                ops.append(('delete_left',))
                length -= 1
            else:
                ops.append(('delete_right',))
                length -= 1

        max_start = length - w + 1
        queries = []
        if max_start > 0:
            for _ in range(rng.randint(0, 3)):
                left = rng.randint(0, max_start - 1)
                right = rng.randint(left, max_start - 1)
                threshold = rng.randint(1, 13)
                queries.append((left, right, threshold))
        cases.append((values, w, ops, queries))

    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        values = [rng.randint(1, 1000) for _ in range(n)]
        w = 16
        ops = []
        length = n
        for _ in range(80000):
            if rng.random() < 0.5:
                ops.append(('insert_right', rng.randint(1, 1000)))
                length += 1
            else:
                ops.append(('delete_left',))
                length -= 1

        max_start = length - w + 1
        queries = []
        for _ in range(50000):
            left = rng.randint(0, max_start - 1)
            right = rng.randint(left, min(max_start - 1, left + 20000))
            threshold = rng.randint(1, 100)
            queries.append((left, right, threshold))
        cases.append((values, w, ops, queries))
    return cases
