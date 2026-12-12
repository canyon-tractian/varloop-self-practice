SPEC = '''
bitonic_xor_window_minimum_cover(s, k, target)

You are given a circular binary string s of length n and a fixed window length k. The string is guaranteed to be bitonic: after a suitable rotation it consists of one nondecreasing arc and one nonincreasing arc, equivalently it has at most two runs of equal bits around the circle. Windows are all cyclic intervals of length k starting at each index 0..n-1. The xor of a window is the xor of its bit values. You may flip any bit (0<->1) at most once. Find the minimum number of flips so that every cyclic length-k window has xor equal to target. Return that minimum as an integer. Return -1 if no set of flips can satisfy all windows. If n=0, return 0.

Rules:
- s is a string of '0' and '1'; n=len(s).
- For n>=1, 1 <= k <= n; target is 0 or 1.
- Bits are indexed modulo n.
- A window starting at i contains s[(i+j) mod n] for j=0..k-1.
- The xor of a window after flips is the xor of (bit xor flip_bit) over the window.
- flip_bit is 1 for a flipped bit and 0 otherwise.
- Return the minimum Hamming weight of flip_bit satisfying all window equations, or -1.

Input size limits: 0 <= n <= 200000, 1 <= k <= n for n>=1, target in {0,1}. The solution must handle the largest sizes in about a second.

Worked example: s='0011', k=2, target=0. The cyclic windows are '00', '01', '11', '10', with initial xors 0, 1, 0, 1. Flipping bits 2 and 3 makes the string '0000', giving all window xors 0. Fewer than 2 flips cannot make all four windows xor 0, so the return value is 2.
'''

ENTRY = "bitonic_xor_window_minimum_cover"

def brute(s, k, target):
    n = len(s)
    if n == 0:
        return 0
    best = None
    for mask in range(1 << n):
        x = [(mask >> i) & 1 for i in range(n)]
        ok = True
        for i in range(n):
            acc = 0
            for j in range(k):
                bit = 1 if s[(i + j) % n] == '1' else 0
                acc ^= bit ^ x[(i + j) % n]
            if acc != target:
                ok = False
                break
        if ok:
            weight = bin(mask).count('1')
            if best is None or weight < best:
                best = weight
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        ("", 0, 0),
        ("0", 1, 0),
        ("0", 1, 1),
        ("1", 1, 0),
        ("1", 1, 1),
        ("00", 1, 0),
        ("01", 2, 0),
        ("01", 2, 1),
        ("0011", 2, 0),
        ("0011", 2, 1),
        ("0101", 2, 0),
        ("0101", 2, 1),
        ("0000", 4, 0),
        ("1111", 4, 1),
        ("0011", 4, 0),
        ("0011", 4, 1),
        ("010", 2, 1),
        ("011", 2, 0),
        ("011", 3, 1),
        ("101", 2, 1),
        ("110", 2, 0),
        ("1010", 3, 1),
        ("1110", 3, 0),
        ("0000", 2, 1),
        ("000", 2, 1),
        ("0011", 3, 0),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 7)
        if n == 0:
            cases.append(("", 0, rng.randint(0, 1)))
        else:
            s = ''.join(rng.choice('01') for _ in range(n))
            k = rng.randint(1, n)
            target = rng.randint(0, 1)
            cases.append((s, k, target))
    return cases

def gen_large(rng):
    n = 200000
    s = '0' * 100000 + '1' * 100000
    return [
        (s, 1, 1),
        (s, 3, 0),
        (s, n, 1),
    ]
