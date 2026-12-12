SPEC = '''
sliding_window_weighted_quantile_batch(initial, queries)

initial is a list of [value, weight] pairs. value is an integer in [1, 100000], weight is an integer in [1, 100].
queries is a list of operations, applied in order. Each operation is one of:
  ["insert", index, value, weight]  -- insert [value, weight] at 0-based index into the current array
  ["remove", index]                 -- remove the element at 0-based index from the current array
  ["quantile", left, right, k]      -- query the weighted kth-order statistic over current[left:right], left inclusive and right exclusive

For a quantile query, consider the multiset of (value, weight) in current[left:right]. Sort the values. Let cum(v) be the sum of weights of elements with value <= v. The weighted kth-order statistic is the smallest value v such that cum(v) >= k. If k < 1 or k > total weight of the window, the result is None.

Return a list containing one result per quantile operation, in query order. Insert and remove operations produce no output.

Input limits: initial length <= 5000, queries length <= 8000, current array length <= 6000, at most 4000 quantile operations. The solution must handle the largest sizes in about a second.

Worked example:
initial = [[5, 1], [1, 2], [3, 1]]
queries = [["quantile", 0, 3, 3], ["insert", 0, 0, 1], ["quantile", 0, 4, 5]]
Output: [3, 5]
'''

ENTRY = "sliding_window_weighted_quantile_batch"


def brute(initial, queries):
    arr = [(int(v), int(w)) for v, w in initial]
    out = []
    for q in queries:
        op = q[0]
        if op == "insert":
            _, index, value, weight = q
            arr.insert(int(index), (int(value), int(weight)))
        elif op == "remove":
            _, index = q
            del arr[int(index)]
        elif op == "quantile":
            _, left, right, k = q
            left = int(left)
            right = int(right)
            k = int(k)
            window = arr[left:right]
            total = sum(w for _, w in window)
            if k < 1 or k > total:
                out.append(None)
                continue
            cum = 0
            for v, w in sorted(window, key=lambda x: x[0]):
                cum += w
                if cum >= k:
                    out.append(v)
                    break
        else:
            raise ValueError("unknown operation")
    return out


def gen_small(rng):
    cases = [
        ([], []),
        ([[5, 1]], [["quantile", 0, 1, 1]]),
        ([[5, 1]], [["quantile", 0, 1, 2]]),
        ([[5, 2], [5, 3]], [["quantile", 0, 2, 3]]),
        ([[1, 1], [2, 1], [3, 1]], [["quantile", 0, 3, 2]]),
        ([[1, 5], [2, 1]], [["quantile", 0, 2, 6]]),
        ([[100000, 1], [1, 1]], [["quantile", 0, 2, 1]]),
        ([[1, 1], [100000, 1]], [["quantile", 0, 2, 2]]),
        ([[10, 1], [20, 1]], [["insert", 1, 15, 1], ["quantile", 0, 3, 2]]),
        ([[10, 1], [20, 1]], [["remove", 0], ["quantile", 0, 1, 1]]),
        ([[7, 3]], [["quantile", 0, 1, 3]]),
        ([[7, 3]], [["quantile", 0, 1, 4]]),
        ([[1, 1], [1, 1], [2, 1]], [["quantile", 0, 3, 2]]),
        ([[1, 1], [1, 1], [2, 1]], [["quantile", 0, 3, 3]]),
        ([[5, 1], [5, 1], [5, 1]], [["quantile", 0, 3, 2]]),
        ([[3, 2], [4, 1]], [["quantile", 0, 2, 2]]),
        ([[3, 2], [4, 1]], [["quantile", 0, 2, 3]]),
        ([[9, 1]], [["insert", 0, 8, 1], ["insert", 0, 7, 1], ["quantile", 0, 3, 2]]),
        ([[9, 1]], [["remove", 0], ["insert", 0, 4, 1], ["quantile", 0, 1, 1]]),
        ([[1, 10], [2, 1], [3, 1]], [["quantile", 0, 3, 10]]),
        ([[1, 10], [2, 1], [3, 1]], [["quantile", 0, 3, 11]]),
        ([[1, 10], [2, 1], [3, 1]], [["quantile", 0, 3, 12]]),
        ([[50, 1], [50, 1], [50, 1], [50, 1]], [["quantile", 0, 4, 4]]),
        ([[1, 1], [2, 1], [3, 1], [4, 1]], [["quantile", 1, 3, 2]]),
        ([[1, 1], [2, 1], [3, 1], [4, 1]], [["quantile", 0, 4, 3]]),
        ([[1, 1], [2, 1], [3, 1], [4, 1]], [["quantile", 0, 4, 5]]),
        ([[8, 2], [8, 2], [9, 1]], [["quantile", 0, 3, 4]]),
        ([[8, 2], [8, 2], [9, 1]], [["quantile", 0, 3, 5]]),
        ([[2, 1], [1, 1], [3, 1]], [["quantile", 0, 3, 2]]),
        ([[1, 1], [2, 1], [3, 1]], [["quantile", 0, 2, 1]]),
    ]
    return [(list(map(list, init)), [list(q) for q in qs]) for init, qs in cases]


def gen_large(rng):
    out = []
    for _ in range(3):
        n0 = 5000
        initial = [[rng.randint(1, 100000), rng.randint(1, 100)] for _ in range(n0)]
        length = n0
        queries = []
        for _ in range(8000):
            r = rng.random()
            if r < 0.5:
                left = rng.randint(0, length - 1)
                right = rng.randint(left + 1, length)
                queries.append(["quantile", left, right, 1])
            elif r < 0.75:
                if length >= 6000:
                    idx = rng.randrange(length)
                    queries.append(["remove", idx])
                    length -= 1
                else:
                    idx = rng.randint(0, length)
                    queries.append(["insert", idx, rng.randint(1, 100000), rng.randint(1, 100)])
                    length += 1
            else:
                if length <= 1000:
                    idx = rng.randint(0, length)
                    queries.append(["insert", idx, rng.randint(1, 100000), rng.randint(1, 100)])
                    length += 1
                else:
                    idx = rng.randrange(length)
                    queries.append(["remove", idx])
                    length -= 1
        out.append((initial, queries))
    return out
