import random
from fractions import Fraction

SPEC = '''
slope_order_statistics_batch(points, weights, commands)

points is a list of n integer pairs [x, y]. Every x is nonzero. weights is a list of n positive integers. commands is a list of command tuples.

Commands:
- ("swap", i): exchange the weights of adjacent positions i and i + 1 in the weights list. The points stay fixed. Valid range: 0 <= i < n - 1.
- ("rank", i): after all previous commands have been applied, return the 0-based position of point i in the sorted order.
- ("select", k): after all previous commands have been applied, return the original index of the k-th point, 0-based, in the sorted order.

Quadrant of (x, y):
- 0 if x > 0 and y >= 0
- 1 if x < 0 and y > 0
- 2 if x < 0 and y <= 0
- 3 if x > 0 and y < 0

Slope is the rational number y / x. The sort key for point i is:
(quadrant(points[i]), Fraction(points[i][1], points[i][0]), weights[i], i)
ordered lexicographically. Slopes are compared exactly, not as floating point.

Return a list of integers containing the answers to rank and select commands, in command order. Swap commands produce no output.

Input limits: n up to 6000, commands up to 6000, weights positive integers, coordinates integers with nonzero x. A solution must handle the largest sizes in about a second.

Worked example:
points = [[1, 1], [2, 2]]
weights = [10, 5]
commands = [("rank", 0), ("select", 0), ("swap", 0), ("rank", 0), ("select", 0)]
Initial keys are (0, 1, 10, 0) and (0, 1, 5, 1), so the order is [1, 0]. After swapping weights, the order is [0, 1].
Return: [1, 1, 0, 0]
'''

ENTRY = "slope_order_statistics_batch"


def brute(points, weights, commands):
    n = len(points)
    w = list(weights)
    answers = []

    def quadrant(x, y):
        if x > 0:
            return 0 if y >= 0 else 3
        return 1 if y > 0 else 2

    def key(i):
        x, y = points[i]
        return (quadrant(x, y), Fraction(y, x), w[i], i)

    for cmd in commands:
        if cmd[0] == "swap":
            i = cmd[1]
            w[i], w[i + 1] = w[i + 1], w[i]
        elif cmd[0] == "rank":
            i = cmd[1]
            order = sorted(range(n), key=key)
            answers.append(order.index(i))
        elif cmd[0] == "select":
            k = cmd[1]
            order = sorted(range(n), key=key)
            answers.append(order[k])
        else:
            raise ValueError("unknown command")
    return answers


def gen_small(rng):
    cases = [
        ([], [], []),
        ([[1, 2]], [7], [("rank", 0), ("select", 0)]),
        ([[1, 1], [2, 2]], [10, 5], [("rank", 0), ("select", 0), ("swap", 0), ("rank", 0), ("select", 0)]),
        ([[1, 1], [2, 2]], [3, 3], [("rank", 0), ("rank", 1), ("select", 0), ("select", 1)]),
        ([[1, 1], [-1, 1], [-1, -1], [1, -1]], [4, 5, 6, 7], [("rank", 0), ("rank", 1), ("rank", 2), ("rank", 3), ("select", 0), ("select", 3)]),
        ([[1, 0], [-1, 0]], [9, 8], [("rank", 0), ("rank", 1), ("select", 0), ("select", 1)]),
        ([[1000, 1000], [-1000, -1000]], [10 ** 9, 1], [("rank", 0), ("rank", 1), ("select", 0), ("select", 1)]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 5)
        points = []
        weights = []
        for _ in range(n):
            x = rng.choice([-3, -2, -1, 1, 2, 3])
            y = rng.choice([-3, -2, -1, 0, 1, 2, 3])
            points.append([x, y])
            weights.append(rng.randint(1, 6))
        commands = []
        for _ in range(rng.randint(0, 8)):
            if n == 0:
                break
            r = rng.random()
            if n >= 2 and r < 0.3:
                commands.append(("swap", rng.randint(0, n - 2)))
            elif r < 0.65:
                commands.append(("rank", rng.randint(0, n - 1)))
            else:
                commands.append(("select", rng.randint(0, n - 1)))
        cases.append((points, weights, commands))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 6000
        points = []
        weights = []
        for _ in range(n):
            x = rng.randint(-50, 50)
            if x == 0:
                x = 1
            y = rng.randint(-50, 50)
            points.append([x, y])
            weights.append(rng.randint(1, 1000))
        commands = []
        for _ in range(6000):
            r = rng.random()
            if r < 0.35:
                commands.append(("swap", rng.randint(0, n - 2)))
            elif r < 0.70:
                commands.append(("rank", rng.randint(0, n - 1)))
            else:
                commands.append(("select", rng.randint(0, n - 1)))
        cases.append((points, weights, commands))
    return cases
