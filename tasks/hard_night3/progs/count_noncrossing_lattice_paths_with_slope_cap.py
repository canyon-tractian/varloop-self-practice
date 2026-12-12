import random

SPEC = '''
count_noncrossing_lattice_paths_with_slope_cap(n, m, caps)

Count monotone lattice paths from (0, 0) to (n, m) using only steps
(1, 0), (1, 1), and (1, 2). A path is noncrossing when, after every prefix
of k steps, its y-coordinate is at most k (it does not cross the diagonal
y = x). The edge-slope multiset of the path is the multiset of slopes of its
steps. The path is valid when:
  * it has exactly n steps and ends at y = m;
  * at every prefix k = 0..n, y_k <= k;
  * the number of slope-0 steps is at most caps[0], the number of slope-1
    steps is at most caps[1], and the number of slope-2 steps is at most
    caps[2].

Return the number of valid paths as an int.

Input limits: 0 <= n <= 80, 0 <= m <= n, caps is a list of exactly three
nonnegative integers each at most n. The solution must handle the largest
sizes in about a second.

Worked example:
count_noncrossing_lattice_paths_with_slope_cap(2, 1, [1, 1, 1]) == 2
The valid step-slope sequences are (0, 1) and (1, 0).
'''

ENTRY = "count_noncrossing_lattice_paths_with_slope_cap"


def brute(n, m, caps):
    total = 0
    for seq in itertools.product((0, 1, 2), repeat=n):
        y = 0
        counts = [0, 0, 0]
        ok = True
        for k, s in enumerate(seq, start=1):
            y += s
            if y > k:
                ok = False
                break
            counts[s] += 1
        if not ok:
            continue
        if y != m:
            continue
        if any(counts[i] > caps[i] for i in range(3)):
            continue
        total += 1
    return total


def gen_small(rng):
    fixed = [
        (0, 0, [0, 0, 0]),
        (0, 0, [3, 4, 5]),
        (1, 0, [0, 0, 0]),
        (1, 0, [1, 0, 0]),
        (1, 1, [0, 1, 0]),
        (1, 1, [1, 1, 1]),
        (2, 0, [2, 0, 0]),
        (2, 1, [1, 1, 1]),
        (2, 1, [0, 1, 0]),
        (2, 2, [0, 2, 0]),
        (2, 2, [1, 1, 1]),
        (3, 1, [1, 2, 0]),
        (3, 2, [0, 2, 1]),
        (3, 3, [0, 3, 0]),
        (4, 2, [2, 2, 0]),
        (5, 3, [1, 2, 2]),
        (6, 4, [2, 2, 2]),
        (6, 6, [0, 6, 0]),
    ]
    tuples = list(fixed)
    while len(tuples) < 30:
        n = rng.randint(0, 6)
        m = rng.randint(0, n)
        caps = [rng.randint(0, n) for _ in range(3)]
        tuples.append((n, m, caps))
    return tuples


def gen_large(rng):
    return [
        (80, 40, [40, 40, 40]),
        (80, 80, [0, 80, 0]),
        (80, 40, [20, 20, 20]),
    ]
