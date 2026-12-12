SPEC = '''
sliding_automaton_lcp_hard_count(s, q, start, delta, bad)

Given a bit stream s of length n over {'0', '1'}, a deterministic finite automaton with states 0..q-1, start state `start`, transition function `delta`, and a set `bad` of rejected ordered state pairs, count, for every end position i from 1 to n, how many nonempty substrings s[j:i] (0 <= j < i) produce a state sequence from `start` with no consecutive state pair in `bad`.

`delta` is a list of q lists of length 2: `delta[state][bit]` is the next state after reading bit 0 or 1. `bad` is a list of ordered pairs (a, b) meaning the transition from state a to state b is rejected. For a substring, the state sequence is v0 = start, v_t = delta[v_{t-1}][bit(s[j+t-1])], and it is valid iff no consecutive pair (v_{t-1}, v_t) is in `bad`.

Return a list of n integers: result[i-1] is the number of valid substrings ending at position i (1-based). For n = 0 return [].

Limits: n up to 200000, q up to 64, bad up to q*q pairs, alphabet size 2. A correct solution must handle the largest inputs in about a second.

Worked example:
s = "001", q = 2, start = 0,
delta = [[0, 1], [1, 0]],
bad = [(0, 1)]
returns [1, 2, 0].
'''

ENTRY = "sliding_automaton_lcp_hard_count"

def brute(s, q, start, delta, bad):
    bad_set = set((int(a), int(b)) for a, b in bad)
    n = len(s)
    out = []
    for i in range(1, n + 1):
        count = 0
        for j in range(i):
            state = start
            ok = True
            for t in range(j, i):
                bit = 1 if s[t] == '1' else 0
                nxt = delta[state][bit]
                if (state, nxt) in bad_set:
                    ok = False
                    break
                state = nxt
            if ok:
                count += 1
        out.append(count)
    return out

def gen_small(rng):
    cases = [
        ("", 1, 0, [[0, 0]], []),
        ("0", 1, 0, [[0, 0]], []),
        ("1", 1, 0, [[0, 0]], []),
        ("00", 1, 0, [[0, 0]], []),
        ("01", 2, 0, [[0, 1], [1, 0]], []),
        ("001", 2, 0, [[0, 1], [1, 0]], [(0, 1)]),
        ("00", 2, 0, [[0, 1], [1, 0]], [(0, 0)]),
        ("01", 2, 0, [[0, 1], [1, 0]], [(0, 1)]),
        ("10", 2, 0, [[0, 1], [1, 0]], []),
        ("11", 2, 0, [[0, 1], [1, 0]], []),
        ("000", 2, 0, [[0, 1], [1, 0]], [(0, 1)]),
        ("010", 3, 0, [[0, 1], [1, 2], [2, 0]], [(1, 2)]),
        ("001", 3, 0, [[0, 1], [2, 0], [1, 1]], [(0, 1), (1, 1)]),
        ("1", 2, 0, [[0, 1], [1, 0]], [(0, 1)]),
        ("0", 2, 0, [[0, 1], [1, 0]], [(0, 0)]),
        ("00", 2, 0, [[0, 1], [1, 0]], [(0, 0), (0, 1)]),
        ("01", 2, 0, [[0, 1], [1, 0]], [(0, 1), (1, 0)]),
        ("10", 2, 0, [[0, 1], [1, 0]], [(0, 1), (1, 0)]),
        ("11", 2, 0, [[0, 1], [1, 0]], [(0, 1), (1, 0)]),
        ("0000", 1, 0, [[0, 0]], []),
        ("1111", 1, 0, [[0, 0]], [(0, 0)]),
        ("0101", 2, 0, [[1, 0], [0, 1]], [(0, 1), (1, 0)]),
        ("0011", 2, 0, [[0, 1], [1, 0]], [(0, 1), (1, 0)]),
        ("1010", 2, 0, [[1, 0], [0, 1]], [(0, 1), (1, 0)]),
        ("000", 2, 0, [[0, 1], [1, 0]], [(0, 1), (1, 0)]),
    ]
    for _ in range(12):
        q = rng.randint(1, 3)
        start = rng.randrange(q)
        delta = [[rng.randrange(q), rng.randrange(q)] for _ in range(q)]
        bad = []
        for a in range(q):
            for b in range(q):
                if rng.random() < 0.25:
                    bad.append((a, b))
        s = ''.join(rng.choice('01') for _ in range(rng.randint(0, 6)))
        cases.append((s, q, start, delta, bad))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        q = 16
        start = 0
        delta = [[rng.randrange(q), rng.randrange(q)] for _ in range(q)]
        bad = []
        for a in range(q):
            for b in range(q):
                if rng.random() < 0.08:
                    bad.append((a, b))
        s = ''.join(rng.choice('01') for _ in range(n))
        cases.append((s, q, start, delta, bad))
    return cases
