SPEC = '''
suffix_automaton_kth_residue_lex_offset(pattern, strings, r, k, residue)

Compute the answer for the following problem.

Inputs:
- pattern: a binary string over {'0', '1'}, length at most 2000.
- strings: a list of binary strings over {'0', '1'}, length at most 20, each length at most 2000.
- r: an integer with 1 <= r <= 8.
- k: an integer with 1 <= k <= 1000.
- residue: an integer with 0 <= residue < r.

Rules:
- Consider every nonempty contiguous substring of every string in strings.
- Consider distinct substrings only once, even if they come from multiple strings.
- A substring qualifies iff len(substring) % r == residue.
- Sort the qualifying distinct substrings lexicographically. Lexicographic order uses '0' before '1'; if one string is a prefix of another, the shorter string comes first.
- If fewer than k qualifying distinct substrings exist, return -1.
- Otherwise let t be the kth qualifying substring in that sorted order.
- Find the first occurrence of t in pattern. If it occurs, return its 0-based starting index. Otherwise return -1.
- Return -1 whenever the kth qualifying substring does not exist or does not occur in pattern.

Input size limits:
- pattern length <= 2000.
- len(strings) <= 20.
- each string length <= 2000.
- 1 <= r <= 8, 0 <= residue < r, 1 <= k <= 1000.
- The largest allowed inputs must be handled in about a second.

Worked example:
suffix_automaton_kth_residue_lex_offset("010", ["010"], 2, 2, 1)
returns 0.
Reason: qualifying substrings have odd length: "0", "010", and "1". In lexicographic order they are "0", "010", "1". The 2nd is "010", whose first occurrence in "010" starts at index 0.
'''

ENTRY = "suffix_automaton_kth_residue_lex_offset"

def brute(pattern, strings, r, k, residue):
    seen = set()
    for s in strings:
        n = len(s)
        for i in range(n):
            for j in range(i + 1, n + 1):
                sub = s[i:j]
                if len(sub) % r == residue:
                    seen.add(sub)
    arr = sorted(seen)
    if len(arr) < k:
        return -1
    target = arr[k - 1]
    idx = pattern.find(target)
    return idx if idx != -1 else -1

def gen_small(rng):
    tuples = [
        ("", [], 1, 1, 0),
        ("0", ["0"], 1, 1, 0),
        ("0", ["0"], 2, 1, 1),
        ("0", ["0"], 2, 1, 0),
        ("01", ["01"], 2, 1, 0),
        ("01", ["01"], 2, 2, 0),
        ("01", ["01", "10"], 2, 1, 0),
        ("01", ["01", "10"], 2, 2, 0),
        ("00", ["00"], 3, 1, 0),
        ("000", ["000"], 3, 1, 0),
        ("000", ["000"], 3, 2, 0),
        ("010", ["010"], 2, 1, 1),
        ("010", ["010"], 2, 3, 1),
        ("010", ["010"], 2, 4, 1),
        ("11", ["11"], 2, 1, 0),
        ("11", ["11"], 2, 2, 0),
        ("001", ["001"], 2, 1, 1),
        ("001", ["001"], 2, 3, 1),
        ("001", ["001"], 2, 4, 1),
        ("010", ["010", "101"], 2, 1, 1),
        ("010", ["010", "101"], 2, 4, 1),
        ("010", ["010", "101"], 2, 3, 1),
        ("01", ["01", "01"], 2, 1, 0),
        ("01", ["01", "01"], 2, 2, 0),
        ("0", ["0", "0"], 1, 1, 0),
    ]
    while len(tuples) < 30:
        pattern = ''.join(rng.choice('01') for _ in range(rng.randint(0, 6)))
        strings = [
            ''.join(rng.choice('01') for _ in range(rng.randint(0, 5)))
            for _ in range(rng.randint(0, 3))
        ]
        r = rng.randint(1, 3)
        residue = rng.randint(0, r - 1)
        k = rng.randint(1, 4)
        tuples.append((pattern, strings, r, k, residue))
    return tuples

def gen_large(rng):
    def rand_bin(n):
        return ''.join(rng.choice('01') for _ in range(n))

    return [
        (rand_bin(2000), [rand_bin(2000) for _ in range(20)], 7, 1000, 3),
        (rand_bin(2000), [rand_bin(2000) for _ in range(20)], 5, 500, 2),
        (rand_bin(2000), [rand_bin(2000) for _ in range(20)], 8, 1000, 7),
    ]
