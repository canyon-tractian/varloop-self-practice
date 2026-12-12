import random
from collections import Counter

SPEC = '''
online_xor_rank_insert_delete_query(operations) -> list of answers

operations is a list of operation tuples:
- ("add", v): insert v into the multiset.
- ("remove", v): remove one occurrence of v; guaranteed present.
- ("rank", v): query; answer is the number of elements x currently in the multiset such that (x XOR v) < v.
- ("majority",): query; answer is the value w in [0, 2^20) with the greatest frequency in the current multiset; if several values tie, answer the smallest such w. If the multiset is empty, answer -1.

Return a list containing one answer for each rank and majority operation, in the order they appear. add and remove operations produce no output.

Limits: 0 <= len(operations) <= 200000. 0 <= v < 2^20. A solution must handle the largest inputs in about one second.

Worked example:
operations = [("add", 6), ("add", 3), ("add", 5), ("rank", 6), ("majority",), ("remove", 3), ("majority",), ("rank", 7)]
returns [3, 3, 5, 2]
'''

ENTRY = "online_xor_rank_insert_delete_query"

def brute(operations):
    multiset = []
    answers = []
    for op in operations:
        kind = op[0]
        if kind == "add":
            multiset.append(op[1])
        elif kind == "remove":
            multiset.remove(op[1])
        elif kind == "rank":
            v = op[1]
            answers.append(sum(1 for x in multiset if ((x ^ v) < v)))
        elif kind == "majority":
            if not multiset:
                answers.append(-1)
            else:
                counts = Counter(multiset)
                best = max(counts.values())
                answers.append(min(v for v, c in counts.items() if c == best))
        else:
            raise ValueError("unknown operation")
    return answers

def gen_small(rng):
    ops = []
    ops.append([])
    ops.append([("add", 0), ("rank", 0), ("majority",)])
    ops.append([("add", 0), ("add", 0), ("majority",)])
    ops.append([("add", 7), ("rank", 7), ("majority",)])
    ops.append([("add", 0), ("add", 7), ("rank", 7), ("majority",)])
    ops.append([("add", 5), ("add", 5), ("add", 3), ("majority",)])
    ops.append([("add", 6), ("add", 3), ("add", 5), ("rank", 6), ("majority",), ("remove", 3), ("majority",), ("rank", 7)])
    ops.append([("add", 2 ** 20 - 1), ("rank", 2 ** 20 - 1), ("majority",)])
    ops.append([("add", 0), ("add", 2 ** 20 - 1), ("majority",)])
    ops.append([("add", 1), ("add", 2), ("add", 4), ("rank", 7), ("majority",)])

    for _ in range(20):
        op_list = []
        counts = Counter()
        for _ in range(rng.randint(1, 12)):
            r = rng.random()
            if r < 0.55 or not counts:
                v = rng.randrange(0, 8)
                op_list.append(("add", v))
                counts[v] += 1
            else:
                v = rng.choice(list(counts.keys()))
                op_list.append(("remove", v))
                counts[v] -= 1
                if counts[v] == 0:
                    del counts[v]
        for _ in range(rng.randint(0, 3)):
            if rng.random() < 0.5:
                op_list.append(("rank", rng.randrange(0, 8)))
            else:
                op_list.append(("majority",))
        ops.append(op_list)

    return [(op,) for op in ops]

def gen_large(rng):
    results = []
    for _ in range(3):
        op_list = []
        counts = Counter()
        for _ in range(120000):
            v = rng.randrange(0, 2 ** 20)
            op_list.append(("add", v))
            counts[v] += 1
        for _ in range(80000):
            r = rng.random()
            if r < 0.35 and counts:
                v = rng.choice(list(counts.keys()))
                op_list.append(("remove", v))
                counts[v] -= 1
                if counts[v] == 0:
                    del counts[v]
            elif r < 0.75:
                op_list.append(("rank", rng.randrange(0, 2 ** 20)))
            else:
                op_list.append(("majority",))
        results.append((op_list,))
    return results
