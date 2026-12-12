SPEC = '''
xor_label_convex_layer_count(h, labels, allowed_slopes)

You are given n points P_i = (i, h[i]) for i = 0..n-1, n labels labels[i] in {0, 1}, and a list allowed_slopes of integers.

For i < j consider the segment from i to j. It is lower-convex if:
1. the slope (h[j] - h[i]) / (j - i) is an integer and belongs to allowed_slopes;
2. the xor of labels[i..j] is 0;
3. for every k with i < k < j, h[k] >= h[i] + (h[j] - h[i]) * (k - i) / (j - i).

It is upper-convex if the same conditions hold, except condition 3 is h[k] <= h[i] + (h[j] - h[i]) * (k - i) / (j - i).

A point p is counted when p is the right endpoint j of at least one lower-convex segment and the left endpoint i of at least one upper-convex segment. Return the number of such points as an integer.

Constraints: 0 <= n <= 3000; h[i] are integers in [-1000000000, 1000000000]; labels[i] are in {0, 1}; 0 <= len(allowed_slopes) <= 20; allowed_slopes contains distinct integers in [-1000000000, 1000000000]. The largest inputs must be solved in about one second.

Example: xor_label_convex_layer_count([0, 1, 0], [0, 0, 0], [-1, 0, 1]) == 1.
'''

ENTRY = "xor_label_convex_layer_count"

def brute(h, labels, allowed_slopes):
    n = len(h)
    slopes = set(allowed_slopes)
    lower_right = set()
    upper_left = set()

    for i in range(n):
        for j in range(i + 1, n):
            d = j - i
            diff = h[j] - h[i]
            if diff % d != 0:
                continue
            slope = diff // d
            if slope not in slopes:
                continue

            xor_value = 0
            for t in range(i, j + 1):
                xor_value ^= labels[t]
            if xor_value != 0:
                continue

            lower = True
            upper = True
            for k in range(i + 1, j):
                lhs = h[k] * d
                rhs = h[i] * d + diff * (k - i)
                if lhs < rhs:
                    lower = False
                if lhs > rhs:
                    upper = False
                if not lower and not upper:
                    break

            if lower:
                lower_right.add(j)
            if upper:
                upper_left.add(i)

    return len(lower_right & upper_left)

def gen_small(rng):
    return [
        ([], [], []),
        ([7], [0], []),
        ([7], [1], [3]),
        ([0, 0, 0], [0, 0, 0], [0]),
        ([0, 1, 0], [0, 0, 0], [-1, 0, 1]),
        ([0, 1, 0], [0, 1, 0], [-1, 0, 1]),
        ([0, 1, 0], [0, 0, 1], [-1, 0, 1]),
        ([0, 2, 1, 3], [0, 0, 0, 0], [1, -1, 0]),
        ([5, 1, 4, 2, 6], [1, 0, 1, 0, 1], [-2, -1, 0, 1, 2]),
        ([0, 0, 0, 0, 0], [1, 1, 1, 1, 1], [0]),
        ([3, 3, 3, 3], [0, 1, 0, 1], [0]),
        ([0, 5, 1, 4, 2], [0, 0, 0, 0, 0], [-2, -1, 0, 1, 2]),
        ([10, 9, 8, 7, 6], [0, 0, 0, 0, 0], [-1]),
        ([6, 7, 8, 9, 10], [1, 1, 1, 1, 1], [1]),
        ([0, 1, 2, 1, 0], [0, 0, 0, 0, 0], [1, -1, 0]),
        ([0, -1, -2, -1, 0], [0, 0, 0, 0, 0], [-1, 1, 0]),
        ([0, 4, 2, 4, 0], [1, 0, 1, 0, 1], [-2, -1, 0, 1, 2]),
        ([1, 2, 3, 4, 5], [0, 1, 0, 1, 0], [1]),
        ([5, 4, 3, 2, 1], [1, 0, 1, 0, 1], [-1]),
        ([0, 3, 6, 3, 0], [0, 1, 0, 1, 0], [3, -3, 0]),
        ([2, 2, 2, 2, 2], [0, 0, 0, 0, 0], [0]),
        ([0, 1, 1, 1, 0], [0, 0, 0, 0, 0], [1, 0, -1]),
        ([0, 2, 2, 2, 0], [1, 1, 1, 1, 1], [2, 0, -2]),
        ([0, 1, 2, 3, 4, 5], [0, 0, 0, 0, 0, 0], [1]),
        ([5, 4, 3, 2, 1, 0], [1, 1, 1, 1, 1, 1], [-1]),
        ([0, 1, 0, 1, 0, 1], [0, 1, 0, 1, 0, 1], [1, -1]),
        ([0, 0, 1, 0, 0, 1], [0, 0, 1, 0, 0, 1], [1, -1, 0]),
        ([0, 2, 4, 6, 8], [0, 0, 0, 0, 0], [2]),
        ([8, 6, 4, 2, 0], [1, 1, 1, 1, 1], [-2]),
        ([0, 1, 2, 3, 4, 5, 6], [0, 0, 0, 0, 0, 0, 0], [1, 0, -1]),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 3000
        h = [rng.randint(-1000, 1000) for _ in range(n)]
        labels = [rng.randint(0, 1) for _ in range(n)]
        allowed_slopes = sorted(rng.sample(range(-5, 6), k=5))
        cases.append((h, labels, allowed_slopes))
    return cases
