import itertools

SPEC = '''
minimum_bottleneck_xor_route_portals(portals) -> int

You are given an ordered list of nonnegative integer portal labels. A route is a subsequence of the portals that must start with the first portal and end with the last portal; intermediate portals may be skipped. The cost of a route is the maximum bitwise xor of the labels of consecutive chosen portals. Return the minimum possible cost of any route.

Rules:
- portals may be empty or have length 1; return 0 in those cases.
- For length >= 2, the first and last portals are fixed endpoints.
- The xor of two labels is computed bitwise on their nonnegative integer values.
- The bottleneck cost of a route is the maximum xor over all consecutive chosen pairs.
- Return the smallest bottleneck cost achievable by any valid route.

Input limits:
- 0 <= len(portals) <= 1500.
- 0 <= each label < 2^18.
- The solution must handle the largest inputs in about one second.

Worked example:
portals = [1, 2, 3]
Possible routes include [1, 3] with xor 1 ^ 3 = 2, and [1, 2, 3] with xors 1 ^ 2 = 3 and 2 ^ 3 = 1, whose bottleneck is 3.
The minimum bottleneck cost is 2.
'''

ENTRY = "minimum_bottleneck_xor_route_portals"

def brute(portals):
    n = len(portals)
    if n < 2:
        return 0
    best = None
    middle = list(range(1, n - 1))
    for size in range(0, len(middle) + 1):
        for chosen in itertools.combinations(middle, size):
            path = [0] + list(chosen) + [n - 1]
            cost = 0
            for i in range(len(path) - 1):
                cost = max(cost, portals[path[i]] ^ portals[path[i + 1]])
            if best is None or cost < best:
                best = cost
    return best

def gen_small(rng):
    data = [
        [],
        [0],
        [7],
        [0, 0],
        [5, 5],
        [1, 2, 3],
        [1, 2, 3, 4],
        [0, 1, 2, 3, 4, 5],
        [15, 0, 15],
        [8, 9, 1],
        [255, 255, 0],
        [0, 255, 255],
        [10, 20, 30, 40],
        [3, 6, 12, 24],
        [7, 8, 9, 10, 11],
        [1, 3, 5, 7, 9],
        [2, 3, 5, 7, 11],
        [0, 15, 1, 14, 2, 13],
        [9, 9, 9, 9],
        [1, 4, 9, 16, 25],
        [6, 3, 5, 1, 4],
        [12, 8, 4, 2, 1],
        [0, 1, 0, 1, 0, 1],
        [13, 11, 7, 5, 3, 2, 1],
        [2, 1, 3, 4, 5, 6, 7],
        [17, 18, 19, 20],
        [31, 30, 29, 28, 27, 26, 25],
        [0, 1, 2, 3, 4, 5, 6, 7],
        [255, 0, 255, 0, 255],
        [1, 2, 4, 8, 16, 32],
    ]
    return [(list(x),) for x in data]

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 1500
        portals = [rng.randint(0, (1 << 18) - 1) for _ in range(n)]
        tuples.append((portals,))
    return tuples
