import itertools

SPEC = '''
modular_automaton_count_forbidden_run(n, k, states, start, accepting, transitions, forbidden, mod)

Count length-n strings over k symbols that avoid a forbidden state run recognized by a small DFA, computed modulo a prime.

Arguments:
- n: length of the string, 0 <= n <= 1000000000.
- k: alphabet size, 2 <= k <= 4.
- states: list of m state ids, 2 <= m <= 6.
- start: initial state id, in states.
- accepting: list of accepting state ids, each in states.
- transitions: list of m lists, each of length k; transitions[s][a] is the next state after state s and symbol a, and every value is in states.
- forbidden: list of L state ids, 2 <= L <= 3.
- mod: a prime modulus.

For a string s_1...s_n, the DFA state sequence is [start, delta(start, s_1), ..., delta(delta(start, s_1), s_n)], where delta is transitions. The string is valid iff no consecutive L states in this sequence equal forbidden, and the final state is in accepting. Return the number of valid strings modulo mod.

Input size limits: n up to 1000000000, k up to 4, m up to 6, L up to 3. A solution must handle the largest sizes in about a second.

Worked example:
modular_automaton_count_forbidden_run(2, 2, [0, 1], 0, [1], [[0, 1], [1, 0]], [1, 0], 1000003) == 2
'''

ENTRY = "modular_automaton_count_forbidden_run"

def brute(n, k, states, start, accepting, transitions, forbidden, mod):
    acc = set(accepting)
    L = len(forbidden)
    count = 0
    for tup in itertools.product(range(k), repeat=n):
        seq = [start]
        cur = start
        for ch in tup:
            cur = transitions[cur][ch]
            seq.append(cur)
        ok = True
        for i in range(0, len(seq) - L + 1):
            if seq[i:i + L] == forbidden:
                ok = False
                break
        if ok and cur in acc:
            count += 1
    return count % mod

def gen_small(rng):
    T22 = [[0, 1], [1, 0]]
    T23 = [[0, 1, 0], [1, 0, 1]]
    T32 = [[0, 1], [1, 2], [2, 0]]
    T33 = [[0, 1, 2], [1, 2, 0], [2, 0, 1]]
    T22b = [[1, 0], [0, 1]]
    return [
        (0, 2, [0, 1], 0, [0], T22, [0, 1], 1000003),
        (0, 2, [0, 1], 0, [1], T22, [0, 1], 1000003),
        (1, 2, [0, 1], 0, [1], T22, [0, 1], 1000003),
        (1, 2, [0, 1], 0, [1], T22, [1, 0], 1000003),
        (2, 2, [0, 1], 0, [1], T22, [1, 0], 1000003),
        (2, 2, [0, 1], 0, [1], T22, [0, 1], 1000003),
        (2, 2, [0, 1], 0, [], T22, [1, 0], 1000003),
        (2, 3, [0, 1], 0, [1], T23, [0, 1], 1000003),
        (3, 2, [0, 1, 2], 0, [2], T32, [0, 1], 1000003),
        (3, 2, [0, 1, 2], 0, [2], T32, [0, 1, 2], 1000003),
        (3, 2, [0, 1, 2], 0, [2], T32, [2, 0, 1], 1000003),
        (4, 2, [0, 1], 0, [1], T22, [0, 1], 1000003),
        (4, 2, [0, 1], 0, [1], T22, [1, 0], 1000003),
        (4, 2, [0, 1], 0, [1], T22, [0, 1, 0], 1000003),
        (4, 2, [0, 1], 0, [1], T22, [1, 0, 1], 1000003),
        (5, 2, [0, 1], 0, [1], T22, [0, 1], 1000003),
        (5, 2, [0, 1], 0, [1], T22, [1, 0], 1000003),
        (2, 2, [0, 1], 0, [0, 1], T22, [0, 1], 1000003),
        (2, 2, [0, 1], 0, [0, 1], T22, [1, 0], 1000003),
        (2, 2, [0, 1], 0, [1], T22b, [0, 1], 1000003),
        (1, 3, [0, 1], 0, [1], T23, [0, 1], 1000003),
        (2, 3, [0, 1], 0, [1], T23, [0, 1], 1000003),
        (3, 3, [0, 1, 2], 0, [2], T33, [0, 1, 2], 1000003),
        (2, 2, [0, 1, 2], 0, [2], T32, [0, 1, 2], 1000003),
        (2, 2, [0, 1, 2], 0, [2], T32, [0, 1], 1000003),
        (1, 2, [0, 1, 2], 0, [2], T32, [0, 1, 2], 1000003),
        (0, 3, [0, 1], 0, [0], T23, [0, 1], 1000003),
        (2, 2, [0, 1], 0, [1], T22, [0, 1], 2),
        (3, 2, [0, 1], 0, [1], T22, [0, 1], 2),
        (4, 2, [0, 1], 0, [1], T22, [0, 1], 2),
    ]

def gen_large(rng):
    t1 = [[rng.randint(0, 5) for _ in range(4)] for _ in range(6)]
    t2 = [[rng.randint(0, 3) for _ in range(3)] for _ in range(4)]
    t3 = [[rng.randint(0, 2) for _ in range(2)] for _ in range(3)]
    return [
        (10 ** 9, 4, [0, 1, 2, 3, 4, 5], 0, [5], t1, [1, 2, 3], 1000000007),
        (10 ** 9, 3, [0, 1, 2, 3], 0, [3], t2, [0, 1], 1000000007),
        (10 ** 9, 2, [0, 1, 2], 0, [2], t3, [0, 1, 2], 1000000007),
    ]
