SPEC = '''
rolling_run_xor_cursor_query(s, cursors, widths) -> list of bool

You are given a circular binary string s of length n, where n >= 1 and each character is '0' or '1'. For each query i, consider the window of widths[i] consecutive bits starting at cursor position cursors[i], moving forward around the circle modulo n.

For the window bits b_0, ..., b_{k-1}, where k = widths[i]:
- xor_value is b_0 xor b_1 xor ... xor b_{k-1}.
- boundary_count is the number of j in [0, k-2] such that b_j != b_{j+1}. It does not count a wrap-around edge from b_{k-1} back to b_0.
- The query answer is True exactly when xor_value == 0 and boundary_count is odd.

Return a list of bool values, one per query, in the same order as cursors.

Input limits:
- 1 <= n <= 200000.
- 0 <= len(cursors) == len(widths) <= 200000.
- 0 <= cursors[i] < n.
- 1 <= widths[i] <= n.
- s consists only of '0' and '1'.
- The solution must handle the largest sizes in about a second.

Worked example:
s = "0101"
cursors = [0, 1, 2]
widths = [2, 3, 4]
Answers:
- start 0, width 2: bits 0,1; xor_value 1; boundary_count 1 -> False.
- start 1, width 3: bits 1,0,1; xor_value 0; boundary_count 2 -> False.
- start 2, width 4: bits 0,1,0,1; xor_value 0; boundary_count 3 -> True.
Return [False, False, True].
'''

ENTRY = "rolling_run_xor_cursor_query"

def brute(s, cursors, widths):
    n = len(s)
    answers = []
    for start, width in zip(cursors, widths):
        bits = [1 if s[(start + j) % n] == '1' else 0 for j in range(width)]
        xor_value = 0
        for bit in bits:
            xor_value ^= bit
        boundary_count = 0
        for j in range(width - 1):
            if bits[j] != bits[j + 1]:
                boundary_count += 1
        answers.append(xor_value == 0 and boundary_count % 2 == 1)
    return answers

def gen_small(rng):
    cases = [
        ("0", [], []),
        ("0", [0], [1]),
        ("1", [0], [1]),
        ("01", [0], [2]),
        ("01", [1], [2]),
        ("00", [0], [2]),
        ("11", [1], [2]),
        ("010", [0], [3]),
        ("010", [1], [3]),
        ("010", [2], [2]),
        ("0101", [0, 1, 2], [2, 3, 4]),
        ("1010", [0, 1], [4, 2]),
    ]
    for _ in range(18):
        n = rng.randint(1, 8)
        s = ''.join('1' if rng.random() < 0.5 else '0' for _ in range(n))
        m = rng.randint(0, 5)
        cursors = [rng.randrange(n) for _ in range(m)]
        widths = [rng.randint(1, n) for _ in range(m)]
        cases.append((s, cursors, widths))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        s = ''.join('1' if rng.random() < 0.5 else '0' for _ in range(n))
        m = 200000
        cursors = [rng.randrange(n) for _ in range(m)]
        widths = [rng.randint(50000, n) for _ in range(m)]
        cases.append((s, cursors, widths))
    return cases
