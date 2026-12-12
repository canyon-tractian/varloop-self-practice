SPEC = '''
bitset_rotation_orbit_count(n, ones, modulus, residue)

Count distinct nontrivial rotational orbits of fixed-width binary bitmasks.

Inputs:
- n: bitmask width, an integer with 2 <= n <= 3000.
- ones: number of 1 bits in the bitmask, an integer with 0 <= ones <= n.
- modulus: positive integer with 2 <= modulus <= 1000000000.
- residue: integer with 0 <= residue < modulus.

A bitmask is a binary string of length n, read from most-significant bit to least-significant bit, containing exactly `ones` ones.

Two bitmasks are in the same rotational orbit when one can be obtained from the other by cyclic rotation.

A bitmask is nontrivial when its rotational orbit has size exactly n; equivalently, it has no smaller rotational period. Constant bitmasks are not nontrivial.

The residue test is: ones % modulus == residue.

Return the number of distinct nontrivial rotational orbits whose bitmasks satisfy the residue test.

Input size limits: n may be as large as 3000, ones may be as large as 1500, and modulus may be as large as 1000000000. A correct solution must handle the largest sizes in about a second.

Worked example:
bitset_rotation_orbit_count(4, 2, 2, 0) == 1
'''

ENTRY = "bitset_rotation_orbit_count"

def brute(n, ones, modulus, residue):
    if ones % modulus != residue:
        return 0

    def combinations(total, k):
        if k == 0:
            yield ()
            return
        if k > total:
            return

        def rec(start, current):
            if len(current) == k:
                yield tuple(current)
                return
            remaining = k - len(current)
            for i in range(start, total - remaining + 1):
                current.append(i)
                yield from rec(i + 1, current)
                current.pop()

        yield from rec(0, [])

    def rotations(bits):
        return [tuple(bits[i:] + bits[:i]) for i in range(n)]

    seen = set()
    for positions in combinations(n, ones):
        bits = [0] * n
        for p in positions:
            bits[p] = 1
        rots = rotations(bits)
        if len(set(rots)) != n:
            continue
        seen.add(min(rots))
    return len(seen)

def gen_small(rng):
    edge = [
        (2, 0, 2, 0), (2, 1, 2, 1), (2, 2, 2, 0), (2, 1, 3, 1),
        (3, 0, 2, 0), (3, 1, 2, 1), (3, 2, 2, 0), (3, 3, 2, 1),
        (4, 0, 2, 0), (4, 1, 2, 1), (4, 2, 2, 0), (4, 3, 2, 1), (4, 4, 2, 0),
        (5, 2, 3, 2), (5, 3, 2, 1), (6, 2, 4, 2), (6, 3, 2, 1), (6, 4, 3, 1),
        (7, 3, 5, 3), (8, 4, 2, 0), (9, 4, 3, 1), (10, 5, 7, 5),
        (3, 1, 5, 4), (4, 2, 3, 1), (5, 2, 2, 1), (6, 1, 3, 2),
    ]
    out = list(edge)
    for _ in range(12):
        n = rng.randint(2, 6)
        ones = rng.randint(0, n)
        modulus = rng.randint(2, 4)
        residue = rng.randint(0, modulus - 1)
        out.append((n, ones, modulus, residue))
    return out

def gen_large(rng):
    return [
        (3000, 1500, 7, 2),
        (3000, 1500, 5, 0),
        (3000, 1000, 3, 1),
    ]
