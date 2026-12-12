import itertools

SPEC = '''
periodic_automaton_count_le_limit(n, m, start, accept, bound, p)

Count strings of length n over the binary alphabet "01" that are accepted by a fixed periodic automaton and are lexicographically at most bound. Return the count modulo p.

Automaton rule:
- The alphabet is "01", with lexicographic order "0" < "1".
- There are m states, numbered 0 through m-1.
- Reading "0" leaves the current state unchanged.
- Reading "1" changes the state s to (s + 1) mod m.
- The automaton starts in state start.
- A string is accepted iff the state reached after reading it is in accept.
- Lexicographic comparison of two strings of length n is by position, using "0" < "1".

Return value:
- An integer in [0, p): the number of strings s of length n over "01" such that the automaton accepts s and s <= bound, modulo p.

Input limits:
- 0 <= n <= 100000.
- 1 <= m <= 20.
- 0 <= start < m.
- accept is a list of distinct integers in [0, m), possibly empty.
- bound is a string of length n over "01".
- p is a prime, 2 <= p <= 1000000007.
- The largest allowed inputs have n = 100000, m = 20, and p = 1000000007. A correct solution must handle all three largest cases in about a second.

Worked example:
periodic_automaton_count_le_limit(3, 2, 0, [1], "101", 7) returns 3.
The accepted strings of length 3 are those with an odd number of "1"s: "001", "010", "100", and "111". Of these, "001", "010", and "100" are lexicographically at most "101"; "111" is not. The count is 3, and 3 mod 7 is 3.
'''

ENTRY = "periodic_automaton_count_le_limit"

def brute(n, m, start, accept, bound, p):
    accept_set = set(accept)
    count = 0
    for bits in itertools.product("01", repeat=n):
        s = "".join(bits)
        state = start
        for ch in s:
            if ch == "1":
                state = (state + 1) % m
        if state in accept_set and s <= bound:
            count += 1
    return count % p

def gen_small(rng):
    tuples = [
        (0, 1, 0, [0], "", 2),
        (0, 2, 1, [0, 1], "", 3),
        (1, 1, 0, [0], "0", 5),
        (1, 1, 0, [0], "1", 5),
        (1, 2, 0, [1], "0", 7),
        (1, 2, 0, [1], "1", 7),
        (2, 2, 0, [0], "00", 7),
        (2, 2, 0, [0], "01", 7),
        (2, 2, 0, [1], "01", 7),
        (2, 2, 0, [1], "10", 7),
        (2, 2, 1, [0], "11", 7),
        (3, 3, 0, [0], "000", 11),
        (3, 3, 0, [1], "111", 11),
        (3, 3, 2, [2], "101", 13),
        (4, 2, 0, [0, 1], "1111", 7),
        (4, 3, 1, [1], "0101", 5),
        (5, 2, 0, [1], "10101", 7),
        (5, 4, 3, [0, 2], "00000", 11),
        (5, 4, 3, [1, 3], "11111", 13),
        (5, 2, 1, [0], "01010", 7),
    ]
    primes = [2, 3, 5, 7, 11, 13, 17, 19]
    for _ in range(10):
        m = rng.randint(1, 4)
        start = rng.randrange(m)
        accept = [i for i in range(m) if rng.random() < 0.35]
        n = rng.randint(0, 5)
        bound = "".join(rng.choice("01") for _ in range(n))
        p = rng.choice(primes)
        tuples.append((n, m, start, accept, bound, p))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 100000
        m = 20
        start = rng.randrange(m)
        accept = [i for i in range(m) if rng.random() < 0.25]
        bound = "".join(rng.choice("01") for _ in range(n))
        p = 1000000007
        tuples.append((n, m, start, accept, bound, p))
    return tuples
