SPEC = '''
binary_xor_rank_batch_query(n, initial, insertions, queries)

You are given n, the length of every binary string, and binary strings over '0' and '1'.
`initial` is a list of strings of length n. `insertions` is a list of strings of length n that are applied as one batch after `initial`, in the given order. `queries` is a list of pairs (q, s), where q and s are strings of length n.

For a fixed q, define the xor-key of a string x as the integer value of x XOR q, read as a binary number with the leftmost bit most significant. The rank of s among the combined multiset `initial + insertions` is the number of elements t whose xor-key is strictly less than the xor-key of s. Duplicates of s receive the same rank. Return a list of integers, one rank per query, in query order.

Limits: 0 <= n <= 25; len(initial) + len(insertions) <= 50000; len(queries) <= 50000. Each string has length exactly n. The solution must handle the largest sizes in about a second.

Worked example:
binary_xor_rank_batch_query(2, ["00", "11"], ["01"], [("00", "01"), ("11", "00")])
returns [0, 2].
'''

ENTRY = "binary_xor_rank_batch_query"

def brute(n, initial, insertions, queries):
    data = list(initial) + list(insertions)
    out = []
    for q, s in queries:
        target = int(s, 2) ^ int(q, 2)
        rank = 0
        for t in data:
            if (int(t, 2) ^ int(q, 2)) < target:
                rank += 1
        out.append(rank)
    return out

def gen_small(rng):
    tuples = [
        (0, [], [], []),
        (0, [""], [], [("", "")]),
        (1, ["0"], [], [("0", "0")]),
        (1, ["0", "1"], [], [("0", "1")]),
        (1, ["1", "1"], [], [("0", "1")]),
        (2, ["00", "11"], ["01"], [("00", "01"), ("11", "00")]),
        (2, ["00", "00", "11"], [], [("00", "00")]),
        (2, ["00", "00", "11"], [], [("00", "11")]),
        (2, [], ["01", "10"], [("11", "01")]),
        (3, ["000", "111"], ["010"], [("111", "000"), ("000", "111")]),
        (3, ["000", "000", "111", "111"], [], [("111", "000")]),
        (3, [], ["111"], [("000", "111")]),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 3)
        initial = [''.join(rng.choice('01') for _ in range(n)) for _ in range(rng.randint(0, 4))]
        insertions = [''.join(rng.choice('01') for _ in range(n)) for _ in range(rng.randint(0, 2))]
        queries = [
            (''.join(rng.choice('01') for _ in range(n)), ''.join(rng.choice('01') for _ in range(n)))
            for _ in range(rng.randint(0, 4))
        ]
        tuples.append((n, initial, insertions, queries))
    return tuples[:30]

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 25
        initial = [''.join(rng.choice('01') for _ in range(n)) for _ in range(25000)]
        insertions = [''.join(rng.choice('01') for _ in range(n)) for _ in range(25000)]
        queries = [
            (''.join(rng.choice('01') for _ in range(n)), ''.join(rng.choice('01') for _ in range(n)))
            for _ in range(50000)
        ]
        tuples.append((n, initial, insertions, queries))
    return tuples
