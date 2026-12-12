SPEC = '''
polynomial_hash_equal_window_breaks_count(s, t, k)

Task:
  Given two equal-length binary strings s and t over {'0', '1'} and an integer k,
  count the distinct start positions i for which the k-bit window starting at i
  in s is equal to the k-bit window starting at i in t, but the bit immediately
  after that window differs between s and t.

Formal definition:
  Let n = len(s) = len(t).
  If k < 1 or k > n, return 0.
  For each start position i with 0 <= i <= n - k - 1, the window
      W_s(i) = s[i:i+k]
      W_t(i) = t[i:i+k]
  and the following bit
      b_s(i) = s[i+k]
      b_t(i) = t[i+k]
  both exist.
  Position i is a "break" iff W_s(i) == W_t(i) and b_s(i) != b_t(i).
  Return the number of such positions i.

Rules:
  - s and t are always equal length.
  - s and t contain only '0' and '1'.
  - 1 <= k <= min(n, 5000) for valid nonempty inputs.
  - n may be as large as 300000.
  - A correct solution must handle the largest inputs in about one second.

Worked example:
  s = "0011"
  t = "0010"
  k = 2
  n = 4, so i can be 0 or 1.
    i = 0: W_s = "00", W_t = "00" are equal; following bits s[2]='1', t[2]='1' are equal, so not a break.
    i = 1: W_s = "01", W_t = "01" are equal; following bits s[3]='1', t[3]='0' differ, so i=1 is a break.
  Return 1.
'''

ENTRY = "polynomial_hash_equal_window_breaks_count"

def brute(s, t, k):
    n = len(s)
    if n != len(t):
        return 0
    if k < 1 or k > n:
        return 0
    count = 0
    for i in range(0, n - k):
        if s[i:i + k] == t[i:i + k] and s[i + k] != t[i + k]:
            count += 1
    return count

def gen_small(rng):
    return [
        ("", "", 1),
        ("0", "0", 1),
        ("1", "1", 1),
        ("01", "01", 1),
        ("01", "10", 1),
        ("0011", "0010", 2),
        ("0011", "0010", 3),
        ("0101", "0101", 2),
        ("0101", "0111", 2),
        ("0000", "0001", 2),
        ("1010", "1011", 2),
        ("111", "111", 2),
        ("110", "101", 2),
        ("110", "110", 2),
        ("100", "100", 1),
        ("100", "101", 1),
        ("010", "001", 1),
        ("001", "010", 2),
        ("011", "011", 2),
        ("011", "010", 2),
        ("0011", "0011", 1),
        ("0011", "0101", 1),
        ("1010", "0101", 2),
        ("1001", "1001", 3),
        ("1001", "1000", 3),
        ("1111", "1110", 2),
        ("0000", "1111", 2),
        ("010", "010", 3),
        ("0", "1", 1),
        ("1010", "1010", 3),
    ]

def gen_large(rng):
    n = 300000

    def rand_bin():
        return ''.join(rng.choice('01') for _ in range(n))

    return [
        (rand_bin(), rand_bin(), 4000),
        (rand_bin(), rand_bin(), 5000),
        (rand_bin(), rand_bin(), 3000),
    ]
