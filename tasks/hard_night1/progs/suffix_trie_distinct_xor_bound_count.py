import random

SPEC = '''suffix_trie_distinct_xor_bound_count(ops, B, mask)

Maintain a dynamic set of inserted strings and count how many inserted strings are "xor-good".

Input:
- ops: a list of operations. Each operation is either ["insert", s] or ["count"].
- B: an integer bucket bound, 1 <= B <= 1024.
- mask: a nonnegative integer, 0 <= mask < 2^20.
- Strings s are over the alphabet {"0", "1"} and may be empty. The empty string is allowed.
- Inserting a string already in the set has no effect.

Definitions for one inserted string s of length n:
- Consider the n+1 suffixes s[i:] for i = 0, 1, ..., n, including the empty suffix.
- Order these suffixes lexicographically, with the usual rule that a string that is a prefix of another comes first.
- Assign 1-based ranks 1..n+1 in that sorted order.
- For rank r, compute bucket = r XOR mask, where XOR is bitwise xor on nonnegative integers.
- Rank r is "xor-filtered" if bucket < B.
- The string is "xor-good" if at least one suffix rank r is xor-filtered.

Return value:
- A list of integers, one for each ["count"] operation, in order. Each value is the number of distinct inserted strings that are xor-good at that moment.

Input limits:
- ops length is at most about 400.
- Each inserted string length is at most 1500.
- B is at most 1024 and mask is below 2^20.
- The solution must handle the largest sizes in about a second.

Worked example:
ops = [["insert", "01"], ["insert", "1"], ["count"], ["insert", "0"], ["count"]]
B = 3
mask = 1
For "01", suffixes are "01", "1", "". Sorted: "" rank 1, "01" rank 2, "1" rank 3. Buckets with mask 1 are 0, 3, 2; ranks 1 and 3 are xor-filtered, so "01" is xor-good.
For "1", suffixes are "1", "". Sorted: "" rank 1, "1" rank 2. Buckets are 0 and 3; rank 1 is xor-filtered, so "1" is xor-good.
For "0", suffixes are "0", "". Sorted: "" rank 1, "0" rank 2. Buckets are 0 and 3; rank 1 is xor-filtered, so "0" is xor-good.
Thus the two count operations return 2 and 3, so the function returns [2, 3].
'''

ENTRY = "suffix_trie_distinct_xor_bound_count"


def brute(ops, B, mask):
    S = set()
    out = []
    for op in ops:
        if op[0] == "insert":
            S.add(op[1])
        else:
            cnt = 0
            for s in S:
                suffixes = [s[i:] for i in range(len(s) + 1)]
                ranks = sorted(suffixes)
                good = False
                for r, _ in enumerate(ranks, start=1):
                    if (r ^ mask) < B:
                        good = True
                        break
                if good:
                    cnt += 1
            out.append(cnt)
    return out


def gen_small(rng):
    return [
        ([["insert", ""], ["count"]], 1, 0),
        ([["insert", ""], ["insert", ""], ["count"]], 1, 0),
        ([["insert", "0"], ["count"]], 1, 0),
        ([["insert", "1"], ["count"]], 1, 0),
        ([["insert", "0"], ["insert", "1"], ["count"]], 1, 0),
        ([["insert", "01"], ["count"]], 3, 1),
        ([["insert", "11"], ["count"]], 2, 1),
        ([["insert", "00"], ["count"]], 2, 2),
        ([["insert", "01"], ["insert", "10"], ["count"]], 4, 3),
        ([["insert", "0"], ["insert", "0"], ["count"]], 5, 7),
        ([["count"]], 1, 0),
        ([["insert", "1"], ["count"], ["insert", "1"], ["count"]], 2, 1),
        ([["insert", "00"], ["insert", "11"], ["count"]], 3, 5),
        ([["insert", "01"], ["insert", "01"], ["count"]], 4, 4),
        ([["insert", "10"], ["count"]], 2, 3),
        ([["insert", "0"], ["insert", "1"], ["insert", "01"], ["count"]], 2, 0),
        ([["insert", "11"], ["insert", "00"], ["insert", "01"], ["count"]], 3, 2),
        ([["insert", "010"], ["count"]], 4, 1),
        ([["insert", "101"], ["count"]], 4, 2),
        ([["insert", "000"], ["count"]], 5, 3),
        ([["insert", "111"], ["count"]], 5, 4),
        ([["insert", "001"], ["insert", "110"], ["count"]], 6, 5),
        ([["insert", "010"], ["insert", "101"], ["count"]], 7, 6),
        ([["insert", "0"], ["insert", "1"], ["insert", "00"], ["insert", "11"], ["count"]], 8, 7),
        ([["insert", "01"], ["insert", "10"], ["insert", "00"], ["insert", "11"], ["count"]], 9, 8),
        ([["insert", "0000"], ["count"]], 10, 9),
        ([["insert", "1111"], ["count"]], 10, 10),
        ([["insert", "0101"], ["insert", "1010"], ["count"]], 12, 11),
        ([["insert", "0011"], ["insert", "1100"], ["count"]], 13, 12),
        ([["insert", "010"], ["count"], ["insert", "101"], ["count"]], 4, 3),
    ]


def gen_large(rng):
    ops1 = []
    for _ in range(240):
        s = "".join(rng.choice("01") for _ in range(1200))
        ops1.append(["insert", s])
    ops1.append(["count"])

    ops2 = []
    for _ in range(260):
        s = "".join(rng.choice("01") for _ in range(1000))
        ops2.append(["insert", s])
        if len(ops2) % 40 == 0:
            ops2.append(["count"])
    ops2.append(["count"])

    ops3 = []
    for _ in range(180):
        s = "".join(rng.choice("01") for _ in range(1500))
        ops3.append(["insert", s])
    ops3.append(["count"])

    return [
        (ops1, 512, 12345),
        (ops2, 1024, 999999),
        (ops3, 64, 524288),
    ]
