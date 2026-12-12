from collections import Counter

SPEC = '''
online_xor_quantile_edge_count(ops, k, pivot)

Maintain a dynamic multiset of nonnegative integer weights under insert/delete operations.
Each operation is a tuple ("insert", x) or ("delete", x). Deleting a weight that is absent does nothing.
After all operations, let S be the remaining multiset. For each x in S define key(x) = x XOR pivot.
Sort the keys ascending with multiplicity. The kth key, using 1-based rank, is the xor-rank quantile.
Return the number of elements of S whose key equals that kth key.
If k < 1, k > len(S), or S is empty, return -1.

Input limits: ops length up to 200000; weights and pivot are nonnegative integers below 2^30; k is an integer.
The solution must handle the largest inputs in about a second.

Worked example:
ops = [("insert", 1), ("insert", 1), ("insert", 2)], k = 2, pivot = 0
Remaining weights are {1, 1, 2}; keys are {1, 1, 2}; the 2nd smallest key is 1; two elements have key 1.
Return 2.
'''

ENTRY = "online_xor_quantile_edge_count"

def brute(ops, k, pivot):
    weights = []
    for op, x in ops:
        if op == "insert":
            weights.append(x)
        elif op == "delete":
            try:
                weights.remove(x)
            except ValueError:
                pass

    n = len(weights)
    if k < 1 or k > n:
        return -1

    keys = [x ^ pivot for x in weights]

    # O(n^2) stable rank computation: rank of element i is the number of
    # elements that come before it in sorted order.
    ranks = []
    for i in range(n):
        rank = 0
        for j in range(n):
            if keys[j] < keys[i] or (keys[j] == keys[i] and j < i):
                rank += 1
        ranks.append(rank)

    kth_key = keys[ranks.index(k - 1)]
    return sum(1 for key in keys if key == kth_key)

def gen_small(rng):
    tuples = [
        ([], 1, 0),
        ([("insert", 5)], 1, 3),
        ([("insert", 5), ("delete", 5)], 1, 3),
        ([("insert", 5), ("delete", 7)], 1, 3),
        ([("insert", 1), ("insert", 1), ("insert", 2)], 2, 0),
        ([("insert", 0), ("insert", 1), ("insert", 2), ("insert", 3)], 4, 0),
        ([("insert", 1)], 2, 0),
        ([("insert", 1)], 0, 0),
        ([("insert", 7), ("insert", 7), ("insert", 7)], 2, 7),
        ([("insert", 8), ("insert", 9)], 1, 15),
        ([("insert", 10), ("delete", 10), ("insert", 10)], 1, 5),
        ([("insert", 3), ("insert", 6), ("insert", 5)], 2, 3),
    ]

    for _ in range(30):
        n = rng.randint(0, 8)
        ops = []
        for _ in range(n):
            if rng.random() < 0.6:
                ops.append(("insert", rng.randint(0, 7)))
            else:
                ops.append(("delete", rng.randint(0, 7)))

        cnt = Counter()
        for op, x in ops:
            if op == "insert":
                cnt[x] += 1
            else:
                if cnt.get(x, 0) > 0:
                    cnt[x] -= 1
                    if cnt[x] == 0:
                        del cnt[x]

        size = sum(cnt.values())
        k = rng.randint(0, size + 2)
        pivot = rng.randint(0, 7)
        tuples.append((ops, k, pivot))

    return tuples

def gen_large(rng):
    tuples = []
    for i in range(3):
        n = 200000
        ops = []
        for j in range(n):
            if i == 1 and j % 3 == 0:
                ops.append(("delete", j % 1000))
            else:
                ops.append(("insert", (j * 2654435761 + i) % (1 << 30)))

        cnt = Counter()
        for op, x in ops:
            if op == "insert":
                cnt[x] += 1
            else:
                if cnt.get(x, 0) > 0:
                    cnt[x] -= 1
                    if cnt[x] == 0:
                        del cnt[x]

        size = sum(cnt.values())
        k = size // 2 + 1
        pivot = (1234567 + i) % (1 << 30)
        tuples.append((ops, k, pivot))

    return tuples
