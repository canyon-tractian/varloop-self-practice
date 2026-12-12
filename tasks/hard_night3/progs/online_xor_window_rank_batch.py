SPEC = '''online_xor_window_rank_batch(a, w, x, queries)

Given a list a of integers, a window length w, a fixed xor value x, and a list of queries, maintain a sliding window and report the rank of bucket x after each rank query.

Initial window: the first w elements of a if len(a) >= w, otherwise all elements of a.

For the current window, compute cnt[b] = number of elements v in the window such that (v XOR x) == b. Let cx = cnt.get(x, 0). The rank of bucket x is:

1 + |{ b != x : cnt[b] > cx or (cnt[b] == cx and b < x) }|

If x is absent from cnt, cx = 0 and this returns len(cnt) + 1.

Queries are tuples:
- ("push_left", value): insert value at the left edge; if the window becomes larger than w, remove the right edge.
- ("push_right", value): insert value at the right edge; if the window becomes larger than w, remove the left edge.
- ("pop_left",): remove the left edge if the window is nonempty.
- ("pop_right",): remove the right edge if the window is nonempty.
- ("rank",): append the rank of bucket x to the output.

Return a list of integers, one per "rank" query, in query order. Other queries produce no output.

Input limits: 0 <= len(a) <= 60000, 1 <= w <= 5000, len(queries) <= 60000, and all values and x are in [0, 2^20). The solution must handle the largest sizes in about one second.

Worked example:
online_xor_window_rank_batch([1, 2, 3, 4], 2, 1, [("rank",), ("push_right", 5), ("rank",)])
returns [3, 3].
'''

ENTRY = "online_xor_window_rank_batch"

def brute(a, w, x, queries):
    window = list(a[:w]) if len(a) >= w else list(a)
    out = []
    for q in queries:
        op = q[0]
        if op == "push_left":
            window.insert(0, q[1])
            if len(window) > w:
                window.pop()
        elif op == "push_right":
            window.append(q[1])
            if len(window) > w:
                window.pop(0)
        elif op == "pop_left":
            if window:
                window.pop(0)
        elif op == "pop_right":
            if window:
                window.pop()
        elif op == "rank":
            cnt = {}
            for v in window:
                b = v ^ x
                cnt[b] = cnt.get(b, 0) + 1
            cx = cnt.get(x, 0)
            rank = 1
            for b, c in cnt.items():
                if b == x:
                    continue
                if c > cx or (c == cx and b < x):
                    rank += 1
            out.append(rank)
        else:
            raise ValueError("unknown query")
    return out

def gen_small(rng):
    return [
        ([], 1, 0, [("rank",)]),
        ([5], 1, 0, [("rank",)]),
        ([5], 3, 0, [("rank",)]),
        ([1, 2], 2, 1, [("rank",)]),
        ([1, 2, 3, 4], 2, 1, [("rank",), ("push_right", 5), ("rank",)]),
        ([1, 2, 3, 4], 2, 1, [("push_left", 9), ("rank",)]),
        ([7, 7, 7], 2, 3, [("rank",)]),
        ([1, 1, 2, 2], 2, 0, [("rank",)]),
        ([1, 2, 3, 4], 2, 2, [("rank",)]),
        ([0, 0, 0, 0], 2, 0, [("rank",)]),
        ([1, 2, 3, 4], 4, 1, [("rank",)]),
        ([1, 2, 3, 4], 4, 0, [("rank",)]),
        ([1, 2, 3, 4], 4, 1, [("rank",), ("pop_left",), ("rank",)]),
        ([1, 2, 3, 4], 4, 1, [("rank",), ("pop_right",), ("rank",)]),
        ([1, 2, 3, 4], 2, 1, [("push_right", 1), ("rank",)]),
        ([1, 2, 3, 4], 2, 1, [("push_left", 2), ("rank",)]),
        ([1, 2, 3, 4], 2, 1, [("pop_left",), ("rank",)]),
        ([1, 2, 3, 4], 2, 1, [("pop_right",), ("rank",)]),
        ([1, 2, 3, 4], 2, 1, [("rank",), ("rank",)]),
        ([5, 5, 6, 6], 2, 5, [("rank",)]),
        ([5, 6, 5, 6], 2, 5, [("rank",)]),
        ([3, 3, 3, 3], 2, 3, [("rank",)]),
        ([4, 4, 4, 4], 2, 4, [("rank",)]),
        ([1, 2, 3, 4, 5], 3, 1, [("rank",)]),
        ([1, 2, 3, 4, 5], 3, 1, [("push_right", 6), ("rank",)]),
        ([0, 1], 2, 0, [("rank",)]),
        ([0, 1], 2, 1, [("rank",)]),
    ]

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 60000
        w = 5000
        x = rng.randrange(1 << 20)
        a = [rng.randrange(1 << 20) for _ in range(n)]
        queries = []
        for _ in range(60000):
            r = rng.random()
            if r < 0.35:
                queries.append(("push_right", rng.randrange(1 << 20)))
            elif r < 0.65:
                queries.append(("push_left", rng.randrange(1 << 20)))
            elif r < 0.80:
                queries.append(("pop_left",))
            elif r < 0.90:
                queries.append(("pop_right",))
            else:
                queries.append(("rank",))
        tuples.append((a, w, x, queries))
    return tuples
