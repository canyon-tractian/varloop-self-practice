SPEC = '''
string_xor_prefix_collision_count(encoded, positions, cap)

encoded is a list of n integers, each in [0, 255].
positions is a list of m integers, each in [0, n]; repeated entries are allowed.
cap is an integer >= 0.

For a position p, define prefix_xor(p) as the xor of encoded[0:p]; prefix_xor(0) is 0.
Let cnt(v) be the number of entries in positions whose prefix_xor equals v.
An entry satisfies the frequency cap iff cnt(prefix_xor(p)) <= cap.
Return the number of unordered pairs of distinct entries in positions that have equal prefix_xor and whose common value satisfies the frequency cap.

Input limits: 0 <= n <= 200000, 0 <= m <= 200000, 0 <= cap <= 3.
A solution must handle the largest sizes in about a second.

Worked example:
encoded = [1, 2, 3]
positions = [0, 2, 3]
cap = 2

prefix_xor(0) = 0
prefix_xor(2) = 1 ^ 2 = 3
prefix_xor(3) = 1 ^ 2 ^ 3 = 0

Counts: 0 appears 2 times, 3 appears 1 time.
Only value 0 satisfies cap 2, contributing C(2, 2) = 1 pair.
Return 1.
'''

ENTRY = "string_xor_prefix_collision_count"

def brute(encoded, positions, cap):
    xs = []
    for p in positions:
        x = 0
        for v in encoded[:p]:
            x ^= v
        xs.append(x)

    freq = {}
    for x in xs:
        freq[x] = freq.get(x, 0) + 1

    total = 0
    for i in range(len(xs)):
        for j in range(i + 1, len(xs)):
            if xs[i] == xs[j] and freq[xs[i]] <= cap:
                total += 1
    return total

def gen_small(rng):
    out = [
        ([], [], 0),
        ([], [0], 5),
        ([0], [0, 1], 1),
        ([7], [0, 1], 1),
        ([1, 2, 3], [0, 1, 2, 3], 2),
        ([9, 9], [0, 1, 2], 2),
        ([3, 3, 3], [0, 1, 2, 3], 3),
        ([5, 5, 5, 5], [0, 1, 2, 3, 4], 2),
        ([1, 2, 3, 4], [0, 2, 4], 1),
        ([10, 20, 30], [0, 1, 2, 3], 0),
        ([1, 1, 1], [0, 1, 2, 3], 3),
        ([2, 2], [0, 1, 2], 1),
        ([4, 4, 4], [0, 1, 2, 3], 1),
        ([8, 8, 8, 8], [0, 1, 2, 3, 4], 4),
        ([6, 6], [0, 1, 2], 2),
        ([1, 2, 1, 2], [0, 2, 4], 2),
        ([7, 7, 1], [0, 2, 3], 2),
        ([0, 0, 0], [0, 1, 2, 3], 3),
        ([255, 255], [0, 1, 2], 2),
        ([255, 0], [0, 1, 2], 1),
        ([15, 15, 15, 15, 15], [0, 5], 5),
        ([1, 2, 3, 4, 5], [0, 5], 1),
        ([9, 9, 9], [0, 1, 2, 3], 2),
        ([3, 1, 4, 1, 5], [0, 5], 1),
        ([2, 4, 6, 8], [0, 2, 4], 2),
        ([1, 3, 5, 7, 9], [0, 5], 5),
        ([0, 1, 0, 1], [0, 2, 4], 2),
        ([11, 22, 33], [0, 1, 2, 3], 3),
        ([13, 13, 13, 13], [0, 4], 4),
    ]
    for _ in range(5):
        n = rng.randint(0, 4)
        enc = [rng.randrange(4) for _ in range(n)]
        m = rng.randint(0, 4)
        pos = [rng.randint(0, n) for _ in range(m)]
        cap = rng.randint(0, 3)
        out.append((enc, pos, cap))
    return out

def gen_large(rng):
    n = 200000
    m = 200000
    enc1 = [rng.randrange(256) for _ in range(n)]
    pos1 = list(range(0, m))
    enc2 = [rng.randrange(256) for _ in range(n)]
    pos2 = list(range(1, m + 1))
    enc3 = [0] * n
    pos3 = list(range(0, m))
    return [
        (enc1, pos1, 2),
        (enc2, pos2, 1),
        (enc3, pos3, 3),
    ]
