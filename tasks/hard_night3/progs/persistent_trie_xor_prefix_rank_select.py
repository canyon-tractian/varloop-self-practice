SPEC = '''
persistent_trie_xor_prefix_rank_select(bits, ops, queries)

Maintain a persistent xor trie over fixed-width binary keys and answer rank/select queries over prefix masks.

Inputs:
- bits: integer 1..20. Keys are integers 0..2^bits - 1, represented as exactly `bits` bits.
- ops: list of at most 200000 operations, each ["insert", key]. After i operations there is version i; version 0 is empty. Inserting does not mutate earlier versions.
- queries: list of at most 5000 queries, each either:
  - ("rank", version, mask, length)
  - ("select", version, mask, length, k)
  where version is 0..len(ops), length is 0..bits, mask is 0..2^bits - 1, and k is a positive integer.
  Only the high `length` bits of `mask` are used as the prefix; the low bits of `mask` are ignored.
  For length = 0 the prefix is empty and every key matches.
  rank returns the number of keys in `version` whose high `length` bits equal the high `length` bits of `mask`.
  select returns the kth smallest matching key in `version`, counting duplicate keys with multiplicity, or -1 if fewer than k matching keys exist.

Return:
- A list of answers in the same order as queries.

Limits:
- bits <= 20, len(ops) <= 200000, len(queries) <= 5000.
- A correct solution must finish the largest inputs in about one second.

Worked example:
bits = 3
ops = [["insert", 5], ["insert", 6], ["insert", 5]]
queries = [
    ("rank", 3, 0b101, 1),
    ("select", 3, 0b000, 0, 2),
    ("select", 3, 0b110, 2, 2),
]
Version 3 contains {5, 5, 6}.
- rank with length 1 and mask 0b101: prefix bit 1; all three keys have high bit 1, answer 3.
- select with length 0 and k=2: all keys match; sorted keys are [5, 5, 6], answer 5.
- select with length 2 and mask 0b110: prefix 0b11; only key 6 matches, so k=2 gives -1.
Return [3, 5, -1].
'''

ENTRY = "persistent_trie_xor_prefix_rank_select"

def brute(bits, ops, queries):
    versions = [[]]
    for op in ops:
        key = op[1]
        versions.append(versions[-1] + [key])

    answers = []
    for q in queries:
        if q[0] == "rank":
            _, version, mask, length = q
            shift = bits - length
            width = (1 << length) - 1
            prefix = (mask >> shift) & width
            count = 0
            for key in versions[version]:
                if ((key >> shift) & width) == prefix:
                    count += 1
            answers.append(count)
        elif q[0] == "select":
            _, version, mask, length, k = q
            shift = bits - length
            width = (1 << length) - 1
            prefix = (mask >> shift) & width
            vals = sorted(
                key for key in versions[version]
                if ((key >> shift) & width) == prefix
            )
            if k >= 1 and k <= len(vals):
                answers.append(vals[k - 1])
            else:
                answers.append(-1)
        else:
            raise ValueError("unknown query")
    return answers

def gen_small(rng):
    cases = [
        (1, [], []),
        (1, [["insert", 0]], [("rank", 1, 0, 0), ("select", 1, 0, 0, 1)]),
        (1, [["insert", 1]], [("rank", 1, 1, 1), ("select", 1, 1, 1, 1)]),
        (2, [["insert", 0]], [("rank", 1, 0b00, 2), ("select", 1, 0b00, 2, 1)]),
        (2, [["insert", 3]], [("rank", 1, 0b11, 2), ("select", 1, 0b11, 2, 1)]),
        (2, [["insert", 1], ["insert", 1], ["insert", 1]], [("rank", 3, 0b00, 0), ("select", 3, 0b00, 0, 3)]),
        (2, [["insert", 1], ["insert", 2]], [("rank", 2, 0b00, 0), ("select", 2, 0b00, 0, 2)]),
        (2, [["insert", 1], ["insert", 2]], [("select", 2, 0b00, 0, 3)]),
        (3, [["insert", 5], ["insert", 6], ["insert", 5]], [("rank", 3, 0b101, 1), ("select", 3, 0b000, 0, 2), ("select", 3, 0b110, 2, 2)]),
        (3, [["insert", 1], ["insert", 2]], [("rank", 1, 0b000, 1), ("rank", 2, 0b000, 1)]),
        (3, [["insert", 4], ["insert", 4], ["insert", 4]], [("rank", 3, 0b100, 1), ("select", 3, 0b100, 1, 2)]),
        (4, [["insert", 0], ["insert", 15], ["insert", 8]], [("rank", 3, 0b1111, 4), ("select", 3, 0b0000, 0, 2)]),
        (3, [["insert", 7]], [("rank", 1, 0b111, 3), ("select", 1, 0b111, 3, 1)]),
        (3, [["insert", 3]], [("rank", 1, 0b000, 1), ("select", 1, 0b000, 1, 1)]),
        (2, [["insert", 2], ["insert", 3]], [("rank", 2, 0b10, 1), ("select", 2, 0b10, 1, 1)]),
    ]

    for _ in range(20):
        bits = rng.randint(1, 3)
        n = rng.randint(0, 6)
        ops = [["insert", rng.randint(0, (1 << bits) - 1)] for _ in range(n)]
        queries = []
        for _ in range(rng.randint(1, 5)):
            version = rng.randint(0, n)
            length = rng.randint(0, bits)
            mask = rng.randint(0, (1 << bits) - 1)
            if rng.random() < 0.5:
                queries.append(("rank", version, mask, length))
            else:
                queries.append(("select", version, mask, length, rng.randint(1, n + 1)))
        cases.append((bits, ops, queries))

    return cases

def gen_large(rng):
    results = []
    for _ in range(3):
        bits = 20
        n = 200000
        ops = [["insert", rng.randrange(1 << bits)] for _ in range(n)]
        queries = []
        for _ in range(3000):
            version = rng.randint(0, n)
            length = rng.randint(0, bits)
            mask = rng.randrange(1 << bits)
            if rng.random() < 0.5:
                queries.append(("rank", version, mask, length))
            else:
                queries.append(("select", version, mask, length, rng.randint(1, 1000)))
        results.append((bits, ops, queries))
    return results
