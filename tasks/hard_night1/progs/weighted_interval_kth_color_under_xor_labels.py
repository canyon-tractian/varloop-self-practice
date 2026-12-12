import itertools

SPEC = '''weighted_interval_kth_color_under_xor_labels

Signature:
weighted_interval_kth_color_under_xor_labels(intervals, B, k)

Input:
- intervals: list of n triples (l, r, w), where 0 <= l < r <= 10**9 and 1 <= w <= 10**9. Intervals are half-open [l, r).
- B: integer number of colors, 1 <= B <= 4.
- k: integer, 1 <= k <= n. If n == 0, return 0.

Definitions:
- parity(x) is the number of 1 bits in the binary representation of x modulo 2.
- For a color c, consider graph G_c on indices i whose assigned color is c. Join i and j (i != j) iff intervals i and j overlap: l_i < r_j and l_j < r_i.
- Connected components of G_c are color-class components. The weight of a component is the sum of w_i over member indices.
- Collect the weights of all components over all colors. If fewer than k components exist, the value is infinity. Otherwise v_k is the kth smallest component weight, 1-based.
- XOR label parity cost is sum_i parity(c_i XOR w_i), where c_i is the color assigned to interval i.
- Objective = v_k + XOR label parity cost.

Return:
- If intervals is empty: 0.
- Otherwise return the minimum objective over all color assignments. If no assignment yields at least k components, return -1.
- Return an integer only.

Limits:
- n up to 2000, B up to 4, k up to n, l and r up to 10**9, w up to 10**9.
- The solution must handle the largest sizes in about a second.

Worked example:
intervals = [(0, 10, 5), (5, 15, 7)], B = 2, k = 1.
Assigning color 0 to the first interval and color 1 to the second gives two components of weights 5 and 7. v_1 = 5. The parity cost is parity(0 XOR 5) + parity(1 XOR 7) = 0 + 0 = 0. Objective = 5. Return 5.
'''

ENTRY = "weighted_interval_kth_color_under_xor_labels"


def brute(intervals, B, k):
    n = len(intervals)
    if n == 0:
        return 0

    best = None
    for assignment in itertools.product(range(B), repeat=n):
        component_weights = []
        for c in range(B):
            idxs = [i for i, col in enumerate(assignment) if col == c]
            if not idxs:
                continue
            adj = {i: [] for i in idxs}
            for ii in range(len(idxs)):
                i = idxs[ii]
                li, ri, _ = intervals[i]
                for jj in range(ii + 1, len(idxs)):
                    j = idxs[jj]
                    lj, rj, _ = intervals[j]
                    if li < rj and lj < ri:
                        adj[i].append(j)
                        adj[j].append(i)
            seen = set()
            for start in idxs:
                if start in seen:
                    continue
                stack = [start]
                seen.add(start)
                total = 0
                while stack:
                    u = stack.pop()
                    total += intervals[u][2]
                    for v in adj[u]:
                        if v not in seen:
                            seen.add(v)
                            stack.append(v)
                component_weights.append(total)

        if len(component_weights) < k:
            continue

        component_weights.sort()
        v_k = component_weights[k - 1]
        parity_cost = 0
        for i, col in enumerate(assignment):
            parity_cost += bin(col ^ intervals[i][2]).count("1") & 1
        value = v_k + parity_cost
        if best is None or value < best:
            best = value

    return -1 if best is None else best


def gen_small(rng):
    return [
        ([], 3, 1),
        ([(0, 1, 1)], 1, 1),
        ([(0, 1, 1)], 2, 1),
        ([(0, 1, 1)], 3, 1),
        ([(0, 10, 4), (5, 15, 4)], 2, 1),
        ([(0, 10, 4), (5, 15, 4)], 2, 2),
        ([(0, 10, 4), (5, 15, 4)], 1, 1),
        ([(0, 10, 4), (20, 30, 4)], 2, 1),
        ([(0, 10, 4), (20, 30, 4)], 2, 2),
        ([(0, 10, 4), (20, 30, 4)], 1, 2),
        ([(0, 10, 1), (0, 10, 1), (0, 10, 1)], 2, 2),
        ([(0, 10, 1), (0, 10, 1), (0, 10, 1)], 3, 3),
        ([(0, 5, 10), (5, 10, 10), (10, 15, 10)], 2, 2),
        ([(0, 5, 10), (5, 10, 10), (10, 15, 10)], 1, 3),
        ([(0, 10, 100), (1, 2, 1), (3, 4, 1)], 2, 2),
        ([(0, 10, 100), (1, 2, 1), (3, 4, 1)], 2, 3),
        ([(0, 10, 100), (1, 2, 1), (3, 4, 1)], 3, 3),
        ([(0, 10, 7), (2, 3, 7), (4, 5, 7), (6, 7, 7)], 2, 2),
        ([(0, 10, 7), (2, 3, 7), (4, 5, 7), (6, 7, 7)], 2, 4),
        ([(0, 10, 7), (2, 3, 7), (4, 5, 7), (6, 7, 7)], 4, 4),
        ([(0, 100, 10**9)], 2, 1),
        ([(0, 10**9, 1), (5, 10**9, 1)], 2, 2),
        ([(0, 10**9, 10**9), (5, 10**9, 10**9)], 2, 2),
        ([(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 5, 1)], 2, 3),
        ([(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 5, 1)], 3, 5),
        ([(0, 10, 2), (1, 2, 2), (2, 3, 2), (3, 4, 2), (4, 5, 2), (5, 6, 2)], 2, 3),
        ([(0, 10, 2), (1, 2, 2), (2, 3, 2), (3, 4, 2), (4, 5, 2), (5, 6, 2)], 2, 6),
        ([(0, 10, 2), (1, 2, 2), (2, 3, 2), (3, 4, 2), (4, 5, 2), (5, 6, 2)], 3, 6),
        ([(0, 10, 2), (1, 2, 2), (2, 3, 2), (3, 4, 2), (4, 5, 2), (5, 6, 2)], 4, 6),
        ([(0, 10, 2), (1, 2, 2), (2, 3, 2), (3, 4, 2), (4, 5, 2), (5, 6, 2)], 2, 1),
    ]


def gen_large(rng):
    cases = []
    for idx in range(3):
        n = 2000
        B = 2 if idx < 2 else 3
        intervals = []
        for _ in range(n):
            l = rng.randrange(0, 10000)
            r = l + rng.randrange(1, 50)
            w = rng.randrange(1, 1000)
            intervals.append((l, r, w))
        cases.append((intervals, B, 1))
    return cases
