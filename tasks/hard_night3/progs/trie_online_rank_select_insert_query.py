SPEC = '''
trie_online_rank_select_insert_query(operations)

Maintain a dynamic set of binary strings under lexicographic order and answer queries after insertions.

Arguments:
- operations: a list of operation tuples. Each operation is one of:
  - ("insert", key): insert key into the set. Duplicate inserts are ignored.
  - ("rank", key): return the number of inserted keys that are strictly lexicographically smaller than key.
  - ("select", k): return the k-th smallest inserted key, 1-based. If k is not an integer in [1, size], return None.
  - ("contains", key): return True if key is inserted, otherwise False.

Keys are strings over {"0", "1"} with length between 1 and 30. Lexicographic order compares characters from left to right, with "0" < "1"; if one string is a prefix of another, the shorter string is smaller.

Return value:
- A list containing the answers to all "rank", "select", and "contains" operations, in the order they appear. "insert" operations produce no output.

Input size limits:
- operations length up to 30000.
- key length up to 30.
- k in "select" may be any integer; out-of-range values produce None.
- The solution must handle the largest inputs in about one second.

Worked example:
operations = [("insert", "01"), ("insert", "1"), ("insert", "00"), ("rank", "1"), ("select", 2), ("contains", "01")]
The sorted inserted keys are ["00", "01", "1"].
rank("1") = 2 because "00" and "01" are smaller.
select(2) = "01".
contains("01") = True.
Return value: [2, "01", True]
'''

ENTRY = "trie_online_rank_select_insert_query"

def brute(operations):
    keys = set()
    out = []
    for op in operations:
        kind = op[0]
        if kind == "insert":
            keys.add(op[1])
        elif kind == "rank":
            key = op[1]
            out.append(sum(1 for k in keys if k < key))
        elif kind == "select":
            k = op[1]
            if not isinstance(k, int) or isinstance(k, bool) or k < 1:
                out.append(None)
            else:
                ordered = sorted(keys)
                out.append(ordered[k - 1] if k <= len(ordered) else None)
        elif kind == "contains":
            out.append(op[1] in keys)
        else:
            raise ValueError("unknown operation")
    return out

def gen_small(rng):
    cases = [
        ([],),
        ([("insert", "0")],),
        ([("insert", "0"), ("rank", "0")],),
        ([("insert", "0"), ("rank", "1")],),
        ([("insert", "0"), ("select", 1)],),
        ([("insert", "0"), ("select", 2)],),
        ([("insert", "0"), ("select", 0)],),
        ([("insert", "0"), ("select", -1)],),
        ([("insert", "0"), ("insert", "0"), ("select", 1), ("select", 2)],),
        ([("insert", "00"), ("insert", "01"), ("insert", "1"), ("rank", "1"), ("select", 1), ("select", 2), ("select", 3), ("select", 4)],),
        ([("insert", "1"), ("insert", "0"), ("rank", "1"), ("rank", "0")],),
        ([("insert", "01"), ("insert", "1"), ("contains", "01"), ("contains", "10")],),
        ([("insert", "10"), ("insert", "11"), ("rank", "10"), ("select", 1), ("select", 2)],),
        ([("insert", "000"), ("insert", "001"), ("insert", "010"), ("rank", "001"), ("select", 2)],),
        ([("insert", "1"), ("insert", "01"), ("insert", "00"), ("rank", "01"), ("select", 2)],),
        ([("insert", "0"), ("insert", "00"), ("insert", "000"), ("rank", "00"), ("select", 2)],),
        ([("insert", "1"), ("insert", "01"), ("insert", "001"), ("rank", "001"), ("select", 2)],),
        ([("insert", "11"), ("insert", "10"), ("insert", "01"), ("insert", "00"), ("select", 1), ("select", 2), ("select", 3), ("select", 4)],),
    ]
    for _ in range(15):
        ops = []
        insert_count = rng.randint(0, 6)
        for _ in range(insert_count):
            ops.append(("insert", "".join(rng.choice("01") for _ in range(rng.randint(1, 3)))))
        for _ in range(rng.randint(0, 6)):
            r = rng.random()
            if r < 0.4:
                ops.append(("rank", "".join(rng.choice("01") for _ in range(rng.randint(1, 3)))))
            elif r < 0.8:
                ops.append(("select", rng.randint(0, insert_count + 2)))
            else:
                ops.append(("contains", "".join(rng.choice("01") for _ in range(rng.randint(1, 3)))))
        cases.append((ops,))
    return cases

def gen_large(rng):
    cases = []
    for variant in range(3):
        ops = []
        insert_count = 18000
        query_count = 12000
        for _ in range(insert_count):
            ops.append(("insert", "".join(rng.choice("01") for _ in range(30))))
        for i in range(query_count):
            if variant == 0:
                ops.append(("rank", "".join(rng.choice("01") for _ in range(30))))
            elif variant == 1:
                ops.append(("select", rng.randint(1, insert_count + 5)))
            else:
                if i % 3 == 0:
                    ops.append(("rank", "".join(rng.choice("01") for _ in range(30))))
                elif i % 3 == 1:
                    ops.append(("select", rng.randint(1, insert_count + 5)))
                else:
                    ops.append(("contains", "".join(rng.choice("01") for _ in range(30))))
        cases.append((ops,))
    return cases
