import random

SPEC = '''
k_way_merge_kth_element(lists, k)

You are given K sorted ascending lists. The function returns the kth element produced by a fixed draw protocol.

Protocol:
1. Let p_i = 0 for each list i.
2. Repeat rounds. In a round, scan lists in increasing index order. For each list i with p_i < len(lists[i]), draw lists[i][p_i]. Collect the drawn values from this round. Sort them ascending. Append them to output in that sorted order. Advance p_i by one for every list that drew.
3. Stop when len(output) >= k. Return output[k - 1]. If all lists are exhausted before k elements are produced, return None.

Input limits:
- 1 <= K <= 80.
- Each list length is between 0 and 3000.
- Total number of elements is at most 240000.
- k is an integer between 1 and 240000.
- Values are integers between -10^9 and 10^9.
- Every list is sorted in ascending order.
- The solution must handle the largest sizes in about a second.

Worked example:
lists = [[1, 4, 9], [2, 5], [3, 6]], k = 4
Round 1 draws [1, 2, 3], sorted to [1, 2, 3].
Round 2 draws [4, 5, 6], sorted to [4, 5, 6].
Output is [1, 2, 3, 4, 5, 6].
The 4th element is 4, so the function returns 4.

Note: this is not necessarily the globally kth smallest element.
'''

ENTRY = "k_way_merge_kth_element"

def brute(lists, k):
    for target in range(1, k + 1):
        p = [0] * len(lists)
        output = []
        while len(output) < target:
            drawn = []
            advanced = []
            for i, lst in enumerate(lists):
                if p[i] < len(lst):
                    drawn.append(lst[p[i]])
                    advanced.append(i)
            if not drawn:
                return None
            drawn.sort()
            output.extend(drawn)
            for i in advanced:
                p[i] += 1
        if target == k:
            return output[-1]
    return None

def gen_small(rng):
    cases = [
        ([[]], 1),
        ([[], []], 1),
        ([[5]], 1),
        ([[5]], 2),
        ([[1], [1]], 1),
        ([[1], [1]], 2),
        ([[1], [1]], 3),
        ([[1, 2], [3, 4]], 3),
        ([[1, 2, 3], [4, 5, 6]], 4),
        ([[10, 20], [30, 40], [50, 60]], 5),
        ([[-10**9, 10**9], [-10**9, 0, 10**9]], 3),
        ([[7, 7, 8], [7, 9]], 3),
        ([[42]], 1),
        ([[1, 2], []], 2),
        ([[1, 2], []], 3),
        ([[2, 4, 6], [1, 3, 5], [0, 7]], 6),
        ([[100, 200, 300], [150, 250]], 5),
        ([[-5, -1, 0, 5]], 4),
        ([[9], [8], [7], [6]], 3),
        ([[1, 1, 2, 2], [1, 1, 3, 3]], 5),
    ]
    while len(cases) < 25:
        K = rng.randint(1, 4)
        lists = []
        total = 0
        for _ in range(K):
            n = rng.randint(0, 4)
            lst = sorted(rng.randint(-5, 5) for _ in range(n))
            lists.append(lst)
            total += n
        k = rng.randint(1, total + 2)
        cases.append((lists, k))
    return cases

def gen_large(rng):
    cases = []
    for k in (1, 150000, 240000):
        lists = []
        for _ in range(80):
            lists.append(sorted(rng.randint(-10**9, 10**9) for _ in range(3000)))
        cases.append((lists, k))
    return cases
