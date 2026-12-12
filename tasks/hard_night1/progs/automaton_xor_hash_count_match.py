import itertools

SPEC = '''
automaton_xor_hash_count_match(n, alphabet, states, transitions, initial, accepting, hashes, target, p)

Count the length-n strings over alphabet that are accepted by the deterministic finite automaton described by states, transitions, initial, and accepting, and whose xor of the position hashes has the same residue modulo p as target.

Details:
- alphabet is a list of distinct strings. states is S, the number of DFA states, numbered 0..S-1.
- transitions is a complete list of [state, symbol, next_state] triples: for every state s in 0..S-1 and every symbol in alphabet there is exactly one triple.
- initial is the start state. accepting is a list of accepting state ids.
- hashes is a list of n nonnegative integers, one hash per position. The xor of the position hashes is h_0 xor h_1 xor ... xor h_{n-1}; for n=0 it is 0.
- p is a prime. target is an integer with 0 <= target < p. The condition is (xor of hashes) % p == target.
- Return the number of strings over alphabet of length n that end in an accepting state and satisfy the residue condition.

Limits: n <= 1500; |alphabet| <= 3; states <= 12; p <= 997; hashes are nonnegative integers below 2^64; target is in [0, p-1]. The solution must handle the largest cases in about a second.

Worked example: automaton_xor_hash_count_match(2, ["a", "b"], 2, [[0, "a", 1], [0, "b", 0], [1, "a", 0], [1, "b", 1]], 0, [1], [1, 1], 0, 5) returns 2. The accepted strings are "ab" and "ba"; 1 xor 1 = 0 and 0 % 5 == 0.
'''

ENTRY = "automaton_xor_hash_count_match"

def brute(n, alphabet, states, transitions, initial, accepting, hashes, target, p):
    trans = {}
    for triple in transitions:
        s, sym, ns = triple
        trans[(s, sym)] = ns
    acc = set(accepting)
    total = 0
    for tup in itertools.product(alphabet, repeat=n):
        state = initial
        ok = True
        for sym in tup:
            key = (state, sym)
            if key not in trans:
                ok = False
                break
            state = trans[key]
        if not ok or state not in acc:
            continue
        x = 0
        for h in hashes:
            x ^= h
        if x % p == target:
            total += 1
    return total

def gen_small(rng):
    cases = [
        (0, ["a"], 1, [[0, "a", 0]], 0, [0], [], 0, 5),
        (0, ["a"], 1, [[0, "a", 0]], 0, [], [], 0, 5),
        (0, ["a"], 1, [[0, "a", 0]], 0, [0], [], 1, 5),
        (0, [], 1, [], 0, [0], [], 0, 2),
        (0, [], 1, [], 0, [0], [], 1, 2),
        (1, ["a"], 1, [[0, "a", 0]], 0, [0], [7], 2, 5),
        (1, ["a"], 1, [[0, "a", 0]], 0, [0], [7], 3, 5),
        (1, ["a"], 1, [[0, "a", 0]], 0, [0], [0], 0, 2),
        (1, ["a"], 1, [[0, "a", 0]], 0, [0], [1], 1, 2),
        (1, ["a"], 1, [[0, "a", 0]], 0, [0], [1], 0, 2),
        (2, ["a", "b"], 2, [[0, "a", 1], [0, "b", 0], [1, "a", 0], [1, "b", 1]], 0, [1], [1, 1], 0, 5),
        (2, ["a", "b"], 2, [[0, "a", 1], [0, "b", 0], [1, "a", 0], [1, "b", 1]], 0, [1], [1, 2], 3, 5),
        (2, ["a", "b"], 2, [[0, "a", 1], [0, "b", 0], [1, "a", 0], [1, "b", 1]], 0, [1], [1, 2], 4, 5),
        (3, ["a"], 1, [[0, "a", 0]], 0, [0], [5, 5, 5], 5, 7),
        (3, ["a"], 1, [[0, "a", 0]], 0, [0], [5, 5, 5], 6, 7),
        (2, ["a", "b"], 1, [[0, "a", 0], [0, "b", 0]], 0, [0], [3, 3], 0, 2),
        (2, ["a", "b"], 1, [[0, "a", 0], [0, "b", 0]], 0, [0], [1, 2], 3, 5),
        (2, ["a", "b"], 1, [[0, "a", 0], [0, "b", 0]], 0, [0], [1, 2], 4, 5),
        (1, ["a", "b"], 2, [[0, "a", 1], [0, "b", 1], [1, "a", 0], [1, "b", 0]], 0, [1], [9], 4, 5),
        (1, ["a", "b"], 2, [[0, "a", 1], [0, "b", 1], [1, "a", 0], [1, "b", 0]], 0, [0], [9], 4, 5),
    ]
    primes = [2, 3, 5, 7, 11, 13, 17]
    while len(cases) < 30:
        S = rng.randint(1, 3)
        m = rng.randint(1, 2)
        alphabet = [chr(ord("a") + i) for i in range(m)]
        n = rng.randint(0, 3)
        transitions = []
        for s in range(S):
            for sym in alphabet:
                transitions.append([s, sym, rng.randint(0, S - 1)])
        initial = rng.randint(0, S - 1)
        accepting = [s for s in range(S) if rng.random() < 0.5]
        if rng.random() < 0.25:
            accepting = list(range(S))
        hashes = [rng.randint(0, 255) for _ in range(n)]
        p = rng.choice(primes)
        target = rng.randint(0, p - 1)
        cases.append((n, alphabet, S, transitions, initial, accepting, hashes, target, p))
    return cases

def gen_large(rng):
    alphabet = ["a", "b", "c"]
    S = 12
    p = 997
    targets = [0, p - 1, rng.randint(0, p - 1)]
    cases = []
    for target in targets:
        n = 1500
        transitions = []
        for s in range(S):
            for sym in alphabet:
                transitions.append([s, sym, rng.randint(0, S - 1)])
        initial = rng.randint(0, S - 1)
        accepting = [s for s in range(S) if rng.random() < 0.5]
        if not accepting:
            accepting = [0]
        hashes = [rng.randint(0, (1 << 64) - 1) for _ in range(n)]
        cases.append((n, alphabet, S, transitions, initial, accepting, hashes, target, p))
    return cases
