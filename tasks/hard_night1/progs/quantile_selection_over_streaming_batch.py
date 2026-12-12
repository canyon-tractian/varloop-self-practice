import random

SPEC = '''
quantile_selection_over_streaming_batch(operations, queries)

You are given a sequence of offline operations on a multiset of integers and a sequence of queries about that multiset. The multiset is initially empty. Values are integers drawn from a fixed interval and may repeat.

operations is a list of m operations. Each operation is either ["insert", x] or ["delete", x], where x is an integer. "insert" adds one occurrence of x. "delete" removes one occurrence of x if present; otherwise it has no effect.

queries is a list of q queries. Each query is either ["quantile", k] or ["rank", x].
- ["quantile", k]: if the current multiset is empty, or k is not an integer in [1, len(multiset)], return None; otherwise return the kth smallest element, using 1-based indexing.
- ["rank", x]: return the number of elements in the current multiset that are <= x.

The function returns a list of q answers in the same order as queries.

Limits: 0 <= m, q <= 200000. x is an integer in [-1000000000, 1000000000]. k is an integer in [-1000000000, 1000000000]. The total number of operations and queries is at most 400000. The solution must handle the largest sizes in about one second.

Worked example:
operations = [["insert", 5], ["insert", 1], ["insert", 5], ["delete", 5], ["insert", 3]]
queries = [["quantile", 1], ["quantile", 2], ["quantile", 3], ["rank", 5], ["rank", 2], ["quantile", 4]]
After the operations, the multiset is {1, 3, 5}. The answers are [1, 3, 5, 3, 1, None].
'''

ENTRY = "quantile_selection_over_streaming_batch"

def brute(operations, queries):
    s = []
    answers = []
    for op in operations:
        kind = op[0]
        if kind == "insert":
            s.append(op[1])
        elif kind == "delete":
            x = op[1]
            try:
                s.remove(x)
            except ValueError:
                pass
        else:
            raise ValueError("unknown operation")
    for query in queries:
        kind = query[0]
        if kind == "quantile":
            k = query[1]
            if not isinstance(k, int) or isinstance(k, bool):
                answers.append(None)
            elif k < 1 or k > len(s):
                answers.append(None)
            else:
                answers.append(sorted(s)[k - 1])
        elif kind == "rank":
            x = query[1]
            answers.append(sum(1 for v in s if v <= x))
        else:
            raise ValueError("unknown query")
    return answers

def gen_small(rng):
    return [
        ([], []),
        ([], [["quantile", 1], ["rank", 0], ["quantile", 0]]),
        ([["insert", 7]], [["quantile", 1]]),
        ([["insert", 7]], [["quantile", 2], ["quantile", 0], ["quantile", -3]]),
        ([["insert", 7]], [["rank", 6], ["rank", 7], ["rank", 8]]),
        ([["insert", 5], ["insert", 1], ["insert", 5], ["delete", 5], ["insert", 3]], [["quantile", 1], ["quantile", 2], ["quantile", 3], ["rank", 5], ["rank", 2], ["quantile", 4]]),
        ([["insert", -5], ["insert", -5], ["insert", 10]], [["quantile", 1], ["quantile", 2], ["quantile", 3], ["rank", -5], ["rank", 0], ["rank", 10]]),
        ([["insert", 100], ["delete", 100], ["delete", 100]], [["quantile", 1], ["rank", 100]]),
        ([["insert", 3], ["delete", 4]], [["quantile", 1], ["rank", 3]]),
        ([["insert", -100], ["insert", 100]], [["quantile", 1], ["quantile", 2], ["rank", -100], ["rank", 0], ["rank", 100]]),
        ([["insert", 1], ["insert", 2], ["insert", 3], ["insert", 4], ["insert", 5]], [["quantile", 3], ["rank", 3], ["rank", 4]]),
        ([["insert", 2], ["insert", 2], ["insert", 2]], [["quantile", 1], ["quantile", 2], ["quantile", 3], ["rank", 1], ["rank", 2]]),
        ([["insert", 9], ["insert", 9], ["delete", 9]], [["quantile", 1], ["quantile", 2], ["rank", 9]]),
        ([["insert", 0], ["insert", 0]], [["quantile", 1], ["quantile", 2], ["rank", -1], ["rank", 0]]),
        ([["insert", -10], ["insert", -20], ["insert", -30]], [["quantile", 1], ["quantile", 2], ["quantile", 3], ["rank", -25]]),
        ([["insert", 5], ["insert", 5], ["insert", 5], ["delete", 5], ["insert", 5]], [["quantile", 1], ["quantile", 2], ["quantile", 3], ["rank", 5]]),
        ([["insert", 1], ["insert", 2], ["insert", 3], ["delete", 2]], [["quantile", 1], ["quantile", 2], ["quantile", 3], ["rank", 2]]),
        ([["insert", 8], ["insert", 8], ["insert", 8], ["insert", 8]], [["quantile", 4], ["rank", 7], ["rank", 8]]),
        ([["insert", -1], ["insert", -1], ["insert", 1]], [["quantile", 1], ["quantile", 2], ["quantile", 3], ["rank", -1]]),
        ([["insert", 42]], [["quantile", 1], ["rank", 41], ["rank", 42]]),
        ([["insert", 1], ["insert", 2], ["insert", 3], ["insert", 4], ["insert", 5], ["insert", 6], ["insert", 7], ["insert", 8], ["insert", 9], ["insert", 10]], [["quantile", 5], ["rank", 5], ["rank", 10]]),
        ([["insert", 1000], ["insert", -1000]], [["quantile", 1], ["quantile", 2], ["rank", -1000], ["rank", 1000]]),
        ([["insert", 5], ["delete", 5], ["insert", 5]], [["quantile", 1], ["rank", 5]]),
        ([["insert", 7], ["insert", 7], ["delete", 7], ["delete", 7]], [["quantile", 1], ["rank", 7]]),
        ([["insert", 2], ["insert", 4], ["insert", 6], ["insert", 8]], [["quantile", 2], ["quantile", 3], ["rank", 5]]),
        ([["insert", -50], ["insert", -25], ["insert", 0], ["insert", 25], ["insert", 50]], [["quantile", 3], ["rank", 0], ["rank", 24]]),
        ([["insert", 1], ["insert", 1], ["insert", 2], ["insert", 2], ["insert", 3]], [["quantile", 2], ["quantile", 4], ["rank", 2]]),
        ([["insert", 9], ["delete", 9], ["delete", 9], ["insert", 9]], [["quantile", 1], ["rank", 9]]),
    ]

def gen_large(rng):
    tuples = []
    for _ in range(3):
        operations = []
        for _ in range(200000):
            if rng.random() < 0.75:
                operations.append(["insert", rng.randint(-1000000000, 1000000000)])
            else:
                operations.append(["delete", rng.randint(-1000000000, 1000000000)])
        queries = []
        for _ in range(200000):
            if rng.random() < 0.5:
                queries.append(["quantile", rng.randint(-10, 200000)])
            else:
                queries.append(["rank", rng.randint(-1000000000, 1000000000)])
        tuples.append((operations, queries))
    return tuples
