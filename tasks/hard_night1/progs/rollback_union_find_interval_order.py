SPEC = '''
rollback_union_find_interval_order(n, ops)

You are given n positions on a line, indexed 0 through n-1, initially all weights 0.
Each operation is a tuple:
- ("inc", i): add 1 to w[i]
- ("dec", i): subtract 1 from w[i]
- ("add", l, r, delta): add delta to every w[j] with l <= j <= r
- ("query", i): ask for the answer for position i

Adjacent positions j and j+1 are mergeable exactly when w[j] and w[j+1] are both nonzero and have the same sign: both positive or both negative. A merge-connected interval is a maximal run of consecutive positions connected by mergeable adjacency edges. For a query at i, the answer is the length of the merge-connected interval containing i when w[i] != 0, otherwise 0.

Return a list of integer answers for all query operations, in the order they appear.

Limits: 1 <= n <= 100000, 0 <= len(ops) <= 100000, 0 <= i < n, 0 <= l <= r < n, delta is an integer in [-4, 4], and all operations are valid. The largest cases must be handled in about a second.

Example:
n = 5
ops = [("add", 0, 2, 2), ("add", 3, 4, -1), ("query", 1), ("query", 4), ("dec", 1), ("query", 1)]
returns [3, 2, 3]
'''

ENTRY = "rollback_union_find_interval_order"

def brute(n, ops):
    w = [0] * n
    out = []
    for op in ops:
        kind = op[0]
        if kind == "inc":
            w[op[1]] += 1
        elif kind == "dec":
            w[op[1]] -= 1
        elif kind == "add":
            l = op[1]
            r = op[2]
            delta = op[3]
            for j in range(l, r + 1):
                w[j] += delta
        elif kind == "query":
            i = op[1]
            if w[i] == 0:
                out.append(0)
                continue
            left = i
            while left > 0:
                a = w[left - 1]
                b = w[left]
                if a == 0 or b == 0:
                    break
                if (a > 0) != (b > 0):
                    break
                left -= 1
            right = i
            while right < n - 1:
                a = w[right]
                b = w[right + 1]
                if a == 0 or b == 0:
                    break
                if (a > 0) != (b > 0):
                    break
                right += 1
            out.append(right - left + 1)
        else:
            raise ValueError("unknown operation")
    return out

def gen_small(rng):
    return [
        (1, []),
        (1, [("query", 0)]),
        (1, [("inc", 0), ("query", 0)]),
        (1, [("dec", 0), ("query", 0)]),
        (2, [("inc", 0), ("inc", 1), ("query", 0), ("query", 1)]),
        (2, [("inc", 0), ("dec", 1), ("query", 0), ("query", 1)]),
        (3, [("add", 0, 2, 1), ("query", 1)]),
        (3, [("add", 0, 2, -1), ("query", 1)]),
        (3, [("add", 0, 1, 1), ("add", 2, 2, -1), ("query", 0), ("query", 2)]),
        (3, [("add", 0, 2, 1), ("add", 1, 1, -2), ("query", 0), ("query", 1), ("query", 2)]),
        (4, [("add", 0, 3, 1), ("dec", 1), ("dec", 1), ("query", 0), ("query", 1), ("query", 2), ("query", 3)]),
        (5, [("add", 0, 2, 2), ("add", 3, 4, -1), ("query", 1), ("query", 4), ("dec", 1), ("query", 1)]),
        (5, [("add", 0, 4, 1), ("add", 2, 2, -2), ("query", 1), ("query", 2), ("query", 3)]),
        (4, [("add", 0, 3, -1), ("inc", 1), ("query", 0), ("query", 1), ("query", 2), ("query", 3)]),
        (6, [("add", 0, 5, 2), ("add", 2, 3, -5), ("query", 0), ("query", 2), ("query", 3), ("query", 5)]),
        (3, [("inc", 0), ("inc", 0), ("query", 0)]),
        (3, [("dec", 0), ("dec", 0), ("query", 0)]),
        (3, [("add", 0, 2, 0), ("query", 1)]),
        (3, [("add", 1, 1, 5), ("query", 0), ("query", 1), ("query", 2)]),
        (4, [("add", 0, 3, 1), ("add", 0, 3, -1), ("query", 0), ("query", 3)]),
        (4, [("add", 0, 3, 1), ("add", 0, 3, -2), ("query", 0), ("query", 1), ("query", 2), ("query", 3)]),
        (5, [("add", 0, 4, -1), ("add", 2, 2, 2), ("query", 0), ("query", 2), ("query", 4)]),
        (6, [("add", 0, 5, 1), ("add", 1, 4, -2), ("query", 0), ("query", 1), ("query", 2), ("query", 3), ("query", 4), ("query", 5)]),
        (2, [("add", 0, 1, 1), ("add", 0, 1, -1), ("query", 0), ("query", 1)]),
        (4, [("inc", 0), ("inc", 2), ("query", 0), ("query", 1), ("query", 2), ("query", 3)]),
        (4, [("dec", 0), ("dec", 2), ("query", 0), ("query", 1), ("query", 2), ("query", 3)]),
        (5, [("add", 0, 4, 1), ("add", 0, 4, -1), ("add", 2, 2, 3), ("query", 2)]),
        (5, [("add", 0, 4, -1), ("add", 0, 4, 1), ("add", 2, 2, -3), ("query", 2)])
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        ops = []
        for _ in range(100000):
            t = rng.random()
            if t < 0.25:
                ops.append(("inc", rng.randrange(n)))
            elif t < 0.50:
                ops.append(("dec", rng.randrange(n)))
            elif t < 0.80:
                l = rng.randrange(n)
                r = l + rng.randrange(n - l)
                delta = rng.randint(-4, 4)
                ops.append(("add", l, r, delta))
            else:
                ops.append(("query", rng.randrange(n)))
        cases.append((n, ops))
    return cases
