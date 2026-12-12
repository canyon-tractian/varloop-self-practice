SPEC = '''
offline_nearest_xor_prefix_witness_exists_count(A, mask, queries) -> int

Given a list A of n nonnegative integers, a nonnegative bit mask, and a list of query pairs (l, r), compute the prefix xor array P of length n + 1:
  P[0] = 0
  P[i] = P[i - 1] ^ A[i - 1]   for 1 <= i <= n

Define the pruned value of an integer x as c(x) = x & ~mask, i.e. the bits in mask are cleared.

For every prefix index i in [0, n], find its nearest neighbor j(i), the index j != i that minimizes the Hamming weight of c(P[i]) ^ c(P[j]). If several j attain the minimum, choose the smallest j. If n + 1 == 1, set j(i) = -1. The neighbor state of i is j(i).

For each query (l, r), count it exactly when neighbor_state(l) == neighbor_state(r). Queries may have l == r; then they always count. Return the total count as an integer.

Input limits:
  0 <= n <= 30000
  0 <= A[i] < 2^24
  0 <= mask < 2^24
  0 <= len(queries) <= 3000
  for each query, 0 <= l <= n and 0 <= r <= n

The solution must handle the largest sizes in about one second.

Worked example:
  A = [1, 2, 3]
  mask = 0
  queries = [(1, 3), (2, 2)]
  P = [0, 1, 3, 0]
  neighbor states are [3, 0, 1, 0]
  (1, 3) counts because 0 == 0
  (2, 2) counts because 1 == 1
  return 2
'''

ENTRY = "offline_nearest_xor_prefix_witness_exists_count"

def brute(A, mask, queries):
    P = [0]
    for x in A:
        P.append(P[-1] ^ x)
    cP = [x & ~mask for x in P]
    m = len(P)
    neighbor = [-1] * m
    for i in range(m):
        if m == 1:
            neighbor[i] = -1
            continue
        best_dist = None
        best_j = -1
        for j in range(m):
            if j == i:
                continue
            d = bin(cP[i] ^ cP[j]).count('1')
            if best_dist is None or d < best_dist:
                best_dist = d
                best_j = j
        neighbor[i] = best_j
    ans = 0
    for l, r in queries:
        if neighbor[l] == neighbor[r]:
            ans += 1
    return ans

def gen_small(rng):
    cases = [
        ([], 0, []),
        ([], 0, [(0, 0)]),
        ([5], 0, [(0, 1), (0, 0), (1, 1)]),
        ([0], 0, [(0, 1), (0, 0)]),
        ([1, 1], 0, [(0, 2), (1, 2), (0, 1)]),
        ([3, 1], 0b0010, [(0, 2), (1, 2), (0, 1), (1, 1)]),
        ([7, 5, 3], 0b0100, [(0, 3), (1, 2), (2, 3), (0, 0)]),
        ([0, 0, 0, 0], 0b1111, [(0, 4), (1, 3), (2, 2), (0, 2)]),
        ([2, 2, 2], 0b0010, [(0, 3), (1, 2), (0, 1), (2, 3)]),
        ([1, 2, 4, 8], 0b0001, [(0, 4), (1, 3), (2, 2), (3, 4)]),
        ([9, 9, 9, 9], 0, [(0, 4), (1, 3), (2, 2), (0, 1), (3, 4)]),
        ([0, 0, 0, 0, 0, 0], 0b0011, [(0, 6), (1, 5), (2, 4), (3, 3), (0, 6)]),
    ]
    for _ in range(18):
        n = rng.randint(0, 5)
        A = [rng.randint(0, 7) for _ in range(n)]
        mask = rng.randint(0, 7)
        queries = [(rng.randint(0, n), rng.randint(0, n)) for _ in range(rng.randint(0, 6))]
        cases.append((A, mask, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 30000
        A = [rng.randint(0, (1 << 24) - 1) for _ in range(n)]
        mask = rng.randint(0, (1 << 24) - 1)
        queries = [(rng.randint(0, n), rng.randint(0, n)) for _ in range(3000)]
        cases.append((A, mask, queries))
    return cases
