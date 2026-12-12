import random

SPEC = '''
kth_digit_radix_window_rank(values, window, k, queries)

You are given a nonnegative integer array `values` of length n. `window` is a positive integer <= n when n > 0. `k` is an integer between 1 and `window`, inclusive. `queries` is a list of operation tuples processed in order:
- ("set", index, value): replace values[index] with `value`.
- ("query", start): compute the answer for the window values[start:start + window].

For a nonnegative integer x, let digits(x) be its decimal digits without leading zeros; for x = 0 use digits [0]. Count how many times each digit 0-9 occurs in digits(x). Let m be the maximum count. Let d be the smallest digit whose count equals m. Define digit_rank(x) = d + 1, so digit_rank(x) is in 1..10.

For a query, collect digit_rank(x) for every x in the window, sort those ranks in increasing order, and return the kth smallest rank, where k is 1-based. The function returns a list containing one answer for each ("query", start) operation, in the order those operations appear. Set operations produce no output.

Input limits: n up to 120000, window up to 2000, k between 1 and window, queries up to 60000, values up to 10^9, and every index/start is valid for the current array. The solution must handle the largest sizes in about a second.

Worked example:
values = [12, 21, 3]
window = 2
k = 1
queries = [("query", 0), ("set", 0, 30), ("query", 0), ("query", 1)]
digit_rank(12) = 2, digit_rank(21) = 2, digit_rank(3) = 4, digit_rank(30) = 1.
Answers: query at 0 gives 2; after setting index 0 to 30, query at 0 gives 1; query at 1 gives 2.
Return [2, 1, 2].
'''

ENTRY = "kth_digit_radix_window_rank"


def brute(values, window, k, queries):
    a = list(values)
    answers = []

    def digit_rank(x):
        counts = [0] * 10
        for ch in str(x):
            counts[ord(ch) - 48] += 1
        m = max(counts)
        d = 0
        while counts[d] != m:
            d += 1
        return d + 1

    for q in queries:
        op = q[0]
        if op == "set":
            _, index, value = q
            a[index] = value
        elif op == "query":
            _, start = q
            ranks = [digit_rank(x) for x in a[start:start + window]]
            ranks.sort()
            answers.append(ranks[k - 1])
        else:
            raise ValueError("unknown query operation")
    return answers


def gen_small(rng):
    tuples = [
        ([], 1, 1, []),
        ([7], 1, 1, [("query", 0)]),
        ([0], 1, 1, [("query", 0)]),
        ([5, 5, 5], 3, 2, [("query", 0)]),
        ([10, 20, 30], 3, 1, [("query", 0)]),
        ([11, 22, 33], 3, 3, [("query", 0)]),
        ([100, 200, 300], 3, 2, [("query", 0)]),
        ([123, 321, 111], 3, 2, [("query", 0)]),
        ([12, 21, 3], 2, 1, [("query", 0), ("set", 0, 30), ("query", 0), ("query", 1)]),
        ([9, 9, 1], 2, 2, [("query", 0), ("set", 0, 1), ("query", 0)]),
        ([42, 43, 44], 2, 1, [("query", 0), ("query", 1)]),
        ([1000000000], 1, 1, [("query", 0)]),
        ([999999999], 1, 1, [("query", 0)]),
        ([123456789], 1, 1, [("query", 0)]),
        ([777, 888, 999], 3, 1, [("query", 0), ("set", 1, 111), ("query", 0)]),
        ([5, 6, 7, 8], 2, 2, [("query", 0), ("query", 1), ("query", 2)]),
        ([1, 2, 3, 4, 5], 3, 2, [("query", 0), ("query", 1), ("query", 2)]),
        ([10, 11, 12], 2, 2, [("query", 0), ("query", 1)]),
        ([20, 21, 22], 2, 1, [("query", 0), ("query", 1)]),
        ([30, 31, 32], 2, 2, [("query", 0), ("query", 1)]),
        ([40, 41, 42], 2, 1, [("query", 0), ("query", 1)]),
        ([50, 51, 52], 2, 2, [("query", 0), ("query", 1)]),
        ([60, 61, 62], 2, 1, [("query", 0), ("query", 1)]),
        ([70, 71, 72], 2, 2, [("query", 0), ("query", 1)]),
        ([80, 81, 82], 2, 1, [("query", 0), ("query", 1)]),
        ([90, 91, 92], 2, 2, [("query", 0), ("query", 1)]),
    ]
    for _ in range(10):
        n = rng.randint(1, 6)
        window = rng.randint(1, n)
        k = rng.randint(1, window)
        values = [rng.randint(0, 999) for _ in range(n)]
        queries = []
        for _ in range(rng.randint(1, 4)):
            if rng.random() < 0.5:
                queries.append(("set", rng.randrange(n), rng.randint(0, 999)))
            else:
                queries.append(("query", rng.randrange(0, n - window + 1)))
        tuples.append((values, window, k, queries))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 120000
        window = 2000
        k = rng.randint(1, window)
        values = [rng.randint(0, 10 ** 9) for _ in range(n)]
        queries = []
        for _ in range(60000):
            if rng.random() < 0.55:
                queries.append(("set", rng.randrange(n), rng.randint(0, 10 ** 9)))
            else:
                queries.append(("query", rng.randrange(0, n - window + 1)))
        tuples.append((values, window, k, queries))
    return tuples
