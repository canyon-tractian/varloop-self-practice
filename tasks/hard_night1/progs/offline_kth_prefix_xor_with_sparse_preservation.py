SPEC = '''
offline_kth_prefix_xor_with_sparse_preservation

Signature:
offline_kth_prefix_xor_with_sparse_preservation(a, queries)

Input:
- a is a list of n nonnegative integers, 0 <= a[i] < 2^20.
- queries is a list of q triples (l, r, k), where 0 <= l <= r < n, k >= 1.
- Indices are 0-based and inclusive.

For each query (l, r, k):
1. Take the subarray a[l:r+1].
2. Compute its prefix XORs p_j for j = 0, 1, ..., m-1, where m = r-l+1 and
   p_j = a[l] XOR a[l+1] XOR ... XOR a[l+j].
3. Sparse preservation keeps only the prefix XORs p_j that are nonzero; zeros are discarded.
4. Sort the kept values in nondecreasing order.
5. If k <= number of kept values, output the kth smallest kept value (1-based k).
   Otherwise output -1.

Return:
- A list of q integers, one answer per query, in query order.

Limits:
- 0 <= n <= 200000
- 0 <= q <= 200000
- 0 <= a[i] < 2^20
- k >= 1
- The solution must handle the largest sizes in about a second.

Worked example:
a = [1, 2, 3, 4]
queries = [(0, 3, 1), (0, 3, 2), (1, 2, 1), (0, 3, 4)]
For (0, 3): prefix XORs are [1, 3, 0, 4]; kept nonzero values are [1, 3, 4].
For (1, 2): prefix XORs are [2, 1]; kept values are [2, 1], sorted as [1, 2].
Output: [1, 3, 1, -1]
'''

ENTRY = "offline_kth_prefix_xor_with_sparse_preservation"

def brute(a, queries):
    answers = []
    for q in queries:
        l, r, k = q
        p = 0
        kept = []
        for i in range(l, r + 1):
            p ^= a[i]
            if p != 0:
                kept.append(p)
        kept.sort()
        if k <= len(kept):
            answers.append(kept[k - 1])
        else:
            answers.append(-1)
    return answers

def gen_small(rng):
    cases = []
    cases.append(([], []))
    cases.append(([0], [(0, 0, 1)]))
    cases.append(([5], [(0, 0, 1), (0, 0, 2)]))
    cases.append(([1, 2, 3, 4], [(0, 3, 1), (0, 3, 2), (1, 2, 1), (0, 3, 4)]))
    cases.append(([7, 7, 7], [(0, 2, 1), (0, 2, 2), (0, 2, 3), (0, 2, 4)]))
    cases.append(([0, 0, 0], [(0, 2, 1)]))
    cases.append(([1, 1, 1, 1], [(0, 3, 1), (0, 3, 2), (0, 3, 3), (0, 3, 4)]))
    cases.append(([2 ** 20 - 1, 2 ** 20 - 1], [(0, 1, 1), (0, 1, 2)]))
    cases.append(([3, 1, 2], [(0, 2, 1), (0, 2, 2), (0, 2, 3), (0, 2, 4)]))
    cases.append(([9, 9, 9, 9, 9], [(0, 4, 1), (0, 4, 2), (0, 4, 3), (0, 4, 4), (0, 4, 5)]))
    cases.append(([5, 0, 5], [(0, 2, 1), (0, 2, 2), (0, 2, 3)]))
    cases.append(([4, 6, 2], [(0, 2, 1), (0, 2, 2), (0, 2, 3)]))
    cases.append(([1, 2, 4, 8, 16], [(0, 4, 1), (0, 4, 2), (0, 4, 3), (0, 4, 4), (0, 4, 5)]))
    cases.append(([10, 20, 30, 40], [(0, 3, 1), (0, 3, 2), (0, 3, 3), (0, 3, 4)]))
    cases.append(([13, 7, 13, 7, 13], [(0, 4, 1), (0, 4, 2), (0, 4, 3), (0, 4, 4), (0, 4, 5)]))
    for _ in range(15):
        n = rng.randint(1, 6)
        a = [rng.randint(0, 15) for _ in range(n)]
        q = []
        for _ in range(rng.randint(1, 4)):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            k = rng.randint(1, n + 1)
            q.append((l, r, k))
        cases.append((a, q))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        a = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        q = []
        for _ in range(200000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            k = rng.randint(1, r - l + 2)
            q.append((l, r, k))
        cases.append((a, q))
    return cases
