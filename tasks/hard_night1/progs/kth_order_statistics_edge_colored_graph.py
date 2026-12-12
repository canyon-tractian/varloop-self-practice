import random

SPEC = '''
Task: kth_order_statistics_edge_colored_graph

Function signature:
kth_order_statistics_edge_colored_graph(operations)

Input: operations is a list of operations applied in order. An add operation is ["add", l, r, color], where l and r are integers with 1 <= l <= r <= 20000 and color is "R", "G", or "B". A query operation is ["query", k], where k is an integer.

For every interval, it contributes one endpoint occurrence at l and one endpoint occurrence at r, even when l == r. For each distinct endpoint coordinate x and each color c, freq_c(x) is the number of endpoint occurrences of color c at x. Collect the values freq_R(x), freq_G(x), and freq_B(x) for every distinct endpoint coordinate x that exists after all adds before the query. For a query, return the kth smallest value among these collected values, using 1-based indexing. If k is not an integer, is less than 1, or is greater than the number of collected values, return None for that query. Return a list containing one answer per query, in query order.

Limits: operations length at most 50000; at most 30000 add operations and 20000 query operations; coordinates are integers from 1 to 20000; k is an integer from 1 to 120000. A correct solution must finish the largest cases in about one second.

Worked example:
operations = [["add",1,4,"R"], ["add",4,6,"G"], ["add",2,4,"B"], ["query",1], ["query",6], ["query",7], ["query",13]]
returns [0, 0, 1, None]
'''

ENTRY = "kth_order_statistics_edge_colored_graph"


def brute(operations):
    intervals = []
    answers = []
    color_index = {"R": 0, "G": 1, "B": 2}
    for op in operations:
        if op[0] == "add":
            _, l, r, color = op
            intervals.append((l, r, color))
        elif op[0] == "query":
            k = op[1]
            freq = {}
            for l, r, color in intervals:
                idx = color_index[color]
                for x in (l, r):
                    d = freq.setdefault(x, [0, 0, 0])
                    d[idx] += 1
            values = []
            for x in freq:
                values.extend(freq[x])
            values.sort()
            if not isinstance(k, int) or isinstance(k, bool) or k < 1 or k > len(values):
                answers.append(None)
            else:
                answers.append(values[k - 1])
        else:
            raise ValueError("unknown operation")
    return answers


def gen_small(rng):
    cases = [
        ([],),
        ([["query", 1]],),
        ([["add", 5, 5, "R"], ["query", 1], ["query", 2], ["query", 3], ["query", 4]],),
        ([["add", 1, 2, "R"], ["query", 1], ["query", 2], ["query", 3], ["query", 4], ["query", 5], ["query", 6]],),
        ([["add", 1, 2, "R"], ["add", 1, 2, "G"], ["query", 1], ["query", 2], ["query", 3], ["query", 4], ["query", 5], ["query", 6], ["query", 7]],),
        ([["add", 2, 5, "B"], ["add", 2, 5, "B"], ["add", 2, 5, "R"], ["query", 1], ["query", 2], ["query", 3], ["query", 4], ["query", 5], ["query", 6], ["query", 7], ["query", 8], ["query", 9], ["query", 10], ["query", 11], ["query", 12]],),
        ([["add", 1, 3, "R"], ["add", 2, 4, "G"], ["add", 3, 5, "B"], ["query", 1], ["query", 2], ["query", 3], ["query", 4], ["query", 5], ["query", 6], ["query", 7], ["query", 8], ["query", 9], ["query", 10], ["query", 11], ["query", 12]],),
        ([["add", 1, 1, "G"], ["add", 1, 1, "G"], ["query", 1], ["query", 2], ["query", 3], ["query", 4], ["query", 5], ["query", 6]],),
        ([["add", 1, 4, "R"], ["add", 4, 6, "G"], ["add", 2, 4, "B"], ["query", 1], ["query", 6], ["query", 7], ["query", 13]],),
        ([["add", 1, 2, "R"], ["add", 2, 3, "R"], ["add", 3, 4, "R"], ["query", 1], ["query", 2], ["query", 3], ["query", 4], ["query", 5], ["query", 6], ["query", 7], ["query", 8], ["query", 9], ["query", 10], ["query", 11], ["query", 12], ["query", 13], ["query", 14], ["query", 15], ["query", 16]],),
    ]
    while len(cases) < 28:
        ops = []
        for _ in range(rng.randint(0, 4)):
            l = rng.randint(1, 4)
            r = rng.randint(l, 4)
            color = rng.choice(["R", "G", "B"])
            ops.append(["add", l, r, color])
        for _ in range(rng.randint(1, 5)):
            ops.append(["query", rng.randint(1, 12)])
        cases.append((ops,))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        ops = []
        for _ in range(30000):
            l = rng.randint(1, 20000)
            r = rng.randint(l, 20000)
            color = rng.choice(["R", "G", "B"])
            ops.append(["add", l, r, color])
        for _ in range(20000):
            ops.append(["query", rng.randint(1, 120000)])
        cases.append((ops,))
    return cases
