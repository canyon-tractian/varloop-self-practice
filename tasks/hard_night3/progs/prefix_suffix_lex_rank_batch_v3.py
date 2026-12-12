SPEC = '''
prefix_suffix_lex_rank_batch_v3(words, queries)

words is a list of unique binary strings of common length L. queries is a list of query tuples.
Return a list of answers in the same order as queries.

Query forms:
- ("rank", s): return the number of words in words that are strictly lexicographically smaller than s.
- ("select", k): return the k-th smallest word in words, 1-based. If k is not an integer in [1, len(words)], return None.
- ("count_xor", s, b): return the number of words w in words such that the XOR of s and w, interpreted as L-bit integers, has popcount at most b.

All binary strings have the same length L. 0 <= L <= 64, 0 <= len(words) <= 20000, 0 <= len(queries) <= 20000, and 0 <= b <= L. Words are unique. A correct solution must handle the largest sizes in about one second.

Worked example:
words = ["01", "10", "11"]
queries = [("rank", "10"), ("select", 2), ("count_xor", "00", 1)]
return [1, "10", 2]
'''

ENTRY = "prefix_suffix_lex_rank_batch_v3"

def brute(words, queries):
    ws = list(words)
    ordered = sorted(ws)
    answers = []
    for query in queries:
        op = query[0]
        if op == "rank":
            s = query[1]
            answers.append(sum(1 for w in ws if w < s))
        elif op == "select":
            k = query[1]
            if not isinstance(k, int) or isinstance(k, bool) or k < 1 or k > len(ordered):
                answers.append(None)
            else:
                answers.append(ordered[k - 1])
        elif op == "count_xor":
            s = query[1]
            b = query[2]
            count = 0
            for w in ws:
                x = int(s, 2) ^ int(w, 2)
                if bin(x).count("1") <= b:
                    count += 1
            answers.append(count)
        else:
            raise ValueError("unknown query")
    return answers

def gen_small(rng):
    cases = []
    cases.append(([], [("rank", "00"), ("select", 1), ("count_xor", "00", 0)]))
    cases.append((["0"], [("rank", "0"), ("select", 1), ("select", 2), ("count_xor", "0", 0), ("count_xor", "1", 0)]))
    cases.append((["00", "01", "10", "11"], [("rank", "00"), ("rank", "01"), ("rank", "11"), ("select", 1), ("select", 4), ("count_xor", "00", 1), ("count_xor", "00", 2)]))
    cases.append((["1"], [("rank", "0"), ("rank", "1"), ("select", 1), ("count_xor", "1", 0), ("count_xor", "0", 1)]))
    cases.append((["01", "10"], [("rank", "00"), ("rank", "11"), ("select", 1), ("select", 2), ("count_xor", "11", 1)]))
    cases.append((["000", "001", "010", "011", "100", "101", "110", "111"], [("rank", "000"), ("rank", "111"), ("select", 8), ("count_xor", "111", 3)]))
    cases.append((["10", "01"], [("select", 1), ("select", 2), ("rank", "10"), ("count_xor", "11", 0)]))
    cases.append((["001", "010", "100"], [("count_xor", "111", 2), ("count_xor", "000", 1), ("rank", "111")]))
    cases.append((["0", "1"], [("rank", "0"), ("rank", "1"), ("select", 1), ("select", 2), ("count_xor", "1", 1)]))
    cases.append((["11", "00", "01", "10"], [("select", 1), ("select", 2), ("select", 3), ("select", 4), ("count_xor", "01", 1)]))
    cases.append((["101"], [("rank", "100"), ("rank", "101"), ("select", 1), ("count_xor", "101", 0), ("count_xor", "000", 2)]))
    cases.append((["0000", "1111"], [("rank", "0001"), ("rank", "1110"), ("select", 1), ("select", 2), ("count_xor", "1111", 4)]))
    for _ in range(15):
        L = rng.randint(1, 4)
        n = rng.randint(0, 5)
        words = []
        seen = set()
        while len(words) < n:
            w = "".join(rng.choice("01") for _ in range(L))
            if w not in seen:
                seen.add(w)
                words.append(w)
        q = rng.randint(1, 5)
        queries = []
        for _ in range(q):
            op = rng.choice(["rank", "select", "count_xor"])
            if op == "rank":
                s = "".join(rng.choice("01") for _ in range(L))
                queries.append(("rank", s))
            elif op == "select":
                k = rng.randint(0, len(words) + 1)
                queries.append(("select", k))
            else:
                s = "".join(rng.choice("01") for _ in range(L))
                b = rng.randint(0, L)
                queries.append(("count_xor", s, b))
        cases.append((words, queries))
    return cases

def gen_large(rng):
    L = 64
    n = 20000
    q = 20000
    cases = []
    for _ in range(3):
        words = []
        seen = set()
        while len(words) < n:
            w = "".join(rng.choice("01") for _ in range(L))
            if w not in seen:
                seen.add(w)
                words.append(w)
        queries = []
        for _ in range(q):
            op = rng.choice(["rank", "select", "count_xor"])
            if op == "rank":
                s = "".join(rng.choice("01") for _ in range(L))
                queries.append(("rank", s))
            elif op == "select":
                k = rng.randint(1, n)
                queries.append(("select", k))
            else:
                s = "".join(rng.choice("01") for _ in range(L))
                b = rng.randint(0, L)
                queries.append(("count_xor", s, b))
        cases.append((words, queries))
    return cases
