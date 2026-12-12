import random

SPEC = '''
treap_augmentation_rank_select_after_splices(initial_values, operations)

You are given a sequence of n distinct integers in initial_values. Apply operations to a mutable sequence and answer queries.

Operations:
- ("splice", i, j, k): cut the half-open interval [i, j) from the current sequence, remove it, and insert the removed block at 0-based position k in the shortened sequence. Validity: 0 <= i < j <= len(current), and 0 <= k <= len(current) - (j - i).
- ("rank", value): return the 1-based position of value in the current sequence. value is guaranteed to occur exactly once.
- ("select", k): return the value at 1-based position k. Validity: 1 <= k <= len(current).

Return a list containing the answers to rank and select operations, in the order they appear. Splice operations produce no output.

Input size limits: 0 <= n <= 100000; 0 <= len(operations) <= 100000; values are distinct integers in [-10^9, 10^9]; all operations are valid. A solution must handle the largest inputs in about one second.

Worked example:
initial_values = [10, 20, 30, 40]
operations = [("splice", 1, 3, 0), ("select", 1), ("rank", 40), ("select", 4)]
After the splice: remove [20, 30], shortened sequence is [10, 40], inserting at position 0 gives [20, 30, 10, 40]. Answers: select 1 -> 20; rank 40 -> 4; select 4 -> 40. Return [20, 4, 40].
'''

ENTRY = "treap_augmentation_rank_select_after_splices"

def brute(initial_values, operations):
    a = list(initial_values)
    answers = []
    for op in operations:
        kind = op[0]
        if kind == "splice":
            i, j, k = op[1], op[2], op[3]
            block = a[i:j]
            a = a[:i] + a[j:]
            a[k:k] = block
        elif kind == "rank":
            value = op[1]
            answers.append(a.index(value) + 1)
        elif kind == "select":
            k = op[1]
            answers.append(a[k - 1])
        else:
            raise ValueError("unknown operation")
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([7], []),
        ([7], [("select", 1)]),
        ([7], [("rank", 7)]),
        ([7], [("splice", 0, 1, 0), ("select", 1)]),
        ([1, 2, 3, 4], [("select", 4), ("rank", 2)]),
        ([10, 20, 30, 40], [("splice", 1, 3, 0), ("select", 1), ("select", 2), ("select", 3), ("select", 4)]),
        ([10, 20, 30, 40], [("splice", 0, 2, 2), ("select", 1), ("select", 2), ("select", 3), ("select", 4)]),
        ([10, 20, 30, 40], [("splice", 2, 4, 0), ("rank", 40), ("rank", 10)]),
        ([-5, 0, 5], [("rank", -5), ("select", 2)]),
        ([100, 200, 300], [("splice", 0, 3, 0), ("select", 3)]),
        ([1, 2, 3, 4, 5], [("splice", 1, 4, 2), ("select", 1), ("select", 2), ("select", 3), ("select", 4), ("select", 5)]),
        ([1, 2, 3, 4, 5], [("splice", 2, 4, 0), ("select", 1), ("select", 2), ("select", 3), ("select", 4), ("select", 5)]),
        ([9, 8, 7, 6, 5], [("rank", 5), ("select", 1)]),
        ([1, 2, 3], [("splice", 0, 1, 1), ("select", 1), ("select", 2), ("select", 3)]),
        ([1, 2, 3, 4], [("splice", 3, 4, 0), ("rank", 4), ("select", 1)]),
        ([-10 ** 9, 10 ** 9], [("rank", -10 ** 9), ("select", 2)]),
        ([10 ** 9, -10 ** 9], [("rank", 10 ** 9), ("select", 2)]),
    ]
    for _ in range(40):
        n = rng.randint(0, 5)
        values = rng.sample(range(-30, 31), n)
        a = list(values)
        ops = []
        for _ in range(rng.randint(0, 6)):
            if not a:
                break
            r = rng.random()
            if r < 0.45:
                i = rng.randrange(len(a))
                j = rng.randint(i + 1, len(a))
                k = rng.randint(0, len(a) - (j - i))
                ops.append(("splice", i, j, k))
                block = a[i:j]
                a = a[:i] + a[j:]
                a[k:k] = block
            elif r < 0.75:
                ops.append(("rank", rng.choice(a)))
            else:
                ops.append(("select", rng.randint(1, len(a))))
        cases.append((values, ops))
    return cases

def gen_large(rng):
    cases = []
    n = 100000
    m = 100000
    for _ in range(3):
        base = rng.randint(-10 ** 9, 10 ** 9 - n)
        values = list(range(base, base + n))
        ops = []
        for _ in range(m):
            r = rng.random()
            if r < 0.35:
                i = rng.randrange(n)
                j = rng.randint(i + 1, n)
                k = rng.randint(0, n - (j - i))
                ops.append(("splice", i, j, k))
            elif r < 0.70:
                ops.append(("rank", values[rng.randrange(n)]))
            else:
                ops.append(("select", rng.randint(1, n)))
        cases.append((values, ops))
    return cases
