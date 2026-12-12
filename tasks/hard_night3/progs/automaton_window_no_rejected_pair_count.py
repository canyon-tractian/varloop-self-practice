import random

SPEC = '''automaton_window_no_rejected_pair_count(bits, trans, start, rejected_pairs, w)

You are given a bit stream `bits` (a list of 0/1), a finite automaton transition graph `trans`, a start state `start`, a list of rejected state pairs `rejected_pairs`, and a window length `w`.

`trans` is a list of lists: `trans[state][bit]` is the next state after reading `bit` in `state`. States are `0 .. len(trans)-1`. `start` is a valid state. `rejected_pairs` is a list of two-element lists `[u, v]`; a transition from `u` to `v` is rejected.

For each window `bits[i:i+w]`, compute the state after processing the prefix before the window, then follow the automaton through the `w` bits of the window. The window is valid iff no consecutive state pair `(u, v)` produced by those `w` transitions is in `rejected_pairs`. Return the number of valid windows.

Rules:
- `bits` may be empty; `w` may be 1.
- If `len(bits) < w`, return 0.
- All inputs are plain Python literals.
- Limits: `len(bits) <= 200000`, `1 <= w <= 30`, `1 <= len(trans) <= 12`, `0 <= len(rejected_pairs) <= 144`.
- A solution must handle the largest inputs in about one second.

Worked example:
bits = [0, 1, 0, 1]
trans = [[1, 0], [0, 1]]
start = 0
rejected_pairs = [[0, 0]]
w = 2
Returns 2.
'''

ENTRY = "automaton_window_no_rejected_pair_count"

def brute(bits, trans, start, rejected_pairs, w):
    rejected = {(int(u), int(v)) for pair in rejected_pairs for u, v in [pair]}
    n = len(bits)
    if w < 1 or n < w:
        return 0
    count = 0
    for i in range(0, n - w + 1):
        state = start
        for j in range(i):
            state = trans[state][bits[j]]
        ok = True
        for k in range(w):
            nxt = trans[state][bits[i + k]]
            if (state, nxt) in rejected:
                ok = False
                break
            state = nxt
        if ok:
            count += 1
    return count

def gen_small(rng):
    tuples = []
    # Edge cases.
    tuples.append(([], [[0]], 0, [], 1))
    tuples.append(([0], [[0]], 0, [], 1))
    tuples.append(([0, 1], [[1, 0], [0, 1]], 0, [], 3))
    tuples.append(([0, 1], [[1, 0], [0, 1]], 0, [[0, 0]], 1))
    tuples.append(([0, 1, 0, 1], [[1, 0], [0, 1]], 0, [[0, 0]], 2))
    tuples.append(([1, 1, 1, 1], [[1, 1], [1, 1]], 0, [[1, 1]], 2))
    tuples.append(([0, 0, 0], [[0, 1], [1, 0]], 0, [[0, 0], [1, 1]], 2))
    while len(tuples) < 30:
        states = rng.randint(1, 3)
        trans = [[rng.randint(0, states - 1) for _ in (0, 1)] for _ in range(states)]
        m = rng.randint(0, 8)
        bits = [rng.randint(0, 1) for _ in range(m)]
        w = rng.randint(1, 3)
        rejected = []
        for _ in range(rng.randint(0, 3)):
            u = rng.randint(0, states - 1)
            v = rng.randint(0, states - 1)
            rejected.append([u, v])
        tuples.append((bits, trans, rng.randint(0, states - 1), rejected, w))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        states = 8
        trans = [[rng.randint(0, states - 1) for _ in (0, 1)] for _ in range(states)]
        bits = [rng.randint(0, 1) for _ in range(200000)]
        rejected = [[rng.randint(0, states - 1), rng.randint(0, states - 1)] for _ in range(8)]
        tuples.append((bits, trans, 0, rejected, 25))
    return tuples
