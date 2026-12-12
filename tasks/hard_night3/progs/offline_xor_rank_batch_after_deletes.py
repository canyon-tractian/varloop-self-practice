SPEC = '''
offline_xor_rank_batch_after_deletes(ops)

ops is a list of operation tuples. Each operation is one of:
  ("add", x)          insert nonnegative integer x into a multiset
  ("del", x)          remove one occurrence of x if present; otherwise do nothing
  ("rank", v, k)      query the current multiset

For a rank query, return the number of multiset elements y such that
  (y >> k) == (v >> k)
where >> is floor division by 2^k. Equivalently, y and v agree on all bits at positions >= k.

Return a list of integers: the answers to all rank queries, in the order they appear.

Input limits:
  0 <= len(ops) <= 200000
  0 <= x, v <= 2^30 - 1
  0 <= k <= 30
  All operations are valid; deletes may remove absent values and are no-ops.

The solution must handle the largest inputs in about one second.

Worked example:
  ops = [
      ("add", 5),
      ("add", 6),
      ("add", 9),
      ("rank", 5, 2),
      ("del", 5),
      ("rank", 5, 2),
      ("rank", 9, 1),
  ]
  returns [2, 1, 1]
'''

ENTRY = "offline_xor_rank_batch_after_deletes"

def brute(ops):
    multiset = []
    answers = []
    for op in ops:
        kind = op[0]
        if kind == "add":
            multiset.append(op[1])
        elif kind == "del":
            x = op[1]
            if x in multiset:
                multiset.remove(x)
        elif kind == "rank":
            v = op[1]
            k = op[2]
            bucket = v >> k
            answers.append(sum(1 for y in multiset if (y >> k) == bucket))
        else:
            raise ValueError("unknown operation")
    return answers

def gen_small(rng):
    handcrafted = [
        [],
        [("add", 0)],
        [("add", 15), ("rank", 15, 0)],
        [("add", 7), ("del", 7), ("rank", 7, 0)],
        [("add", 7), ("del", 8), ("rank", 7, 0)],
        [("add", 3), ("add", 3), ("rank", 3, 0)],
        [("add", 0), ("add", 15), ("rank", 0, 4)],
        [("add", 16), ("rank", 16, 4)],
        [("add", 5), ("add", 6), ("add", 9), ("rank", 5, 2)],
        [("add", 5), ("add", 6), ("add", 9), ("del", 5), ("rank", 5, 2)],
        [("add", 9), ("rank", 9, 1)],
        [("add", 10), ("add", 11), ("rank", 10, 1)],
        [("add", 1), ("add", 2), ("add", 3), ("rank", 2, 1)],
        [("add", 8), ("add", 9), ("add", 10), ("rank", 9, 2)],
        [("add", 0), ("add", 31), ("rank", 31, 5)],
    ]
    out = [(ops,) for ops in handcrafted]
    for _ in range(15):
        n = rng.randint(0, 10)
        ops = []
        for _ in range(n):
            r = rng.random()
            if r < 0.45:
                ops.append(("add", rng.randint(0, 15)))
            elif r < 0.70:
                ops.append(("del", rng.randint(0, 15)))
            else:
                ops.append(("rank", rng.randint(0, 15), rng.randint(0, 4)))
        out.append((ops,))
    return out

def gen_large(rng):
    tuples = []
    max_value = (1 << 30) - 1
    for _ in range(3):
        ops = []
        for _ in range(200000):
            r = rng.random()
            if r < 0.45:
                ops.append(("add", rng.randint(0, max_value)))
            elif r < 0.70:
                ops.append(("del", rng.randint(0, max_value)))
            else:
                ops.append(("rank", rng.randint(0, max_value), rng.randint(0, 30)))
        tuples.append((ops,))
    return tuples
