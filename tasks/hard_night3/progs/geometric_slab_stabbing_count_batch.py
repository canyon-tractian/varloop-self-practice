import itertools
import random

SPEC = '''Task: geometric_slab_stabbing_count_batch(points, slabs, budget, parity) -> int

Points are integers on a line. Slabs are integer intervals [l, r] with l <= r.
Sort the points by coordinate; duplicate points are distinct points with equal coordinate.
A slab [l, r] separates sorted points p_i and p_j (i < j) iff p_i < l and r < p_j.
A pair is separated iff at least one active slab separates it; otherwise it is merged.
We may remove any subset R of slabs with |R| <= budget and |R| % 2 == parity.
After removal, recompute separation using only active slabs.
Return the number of pairs that are separated before removal but merged after removal.

Input limits: 0 <= len(points) <= 2000, 0 <= len(slabs) <= 2000, 0 <= budget <= 2,
parity in {0, 1}, coordinates in [-1000000000, 1000000000].
The solution must handle the largest sizes in about one second.

Worked example:
points = [0, 10, 20]
slabs = [[5, 15]]
budget = 1
parity = 1
The slab strictly separates 0 and 20. Removing it is allowed (size 1, parity 1),
so the pair becomes merged. Return 1.'''

ENTRY = "geometric_slab_stabbing_count_batch"

def brute(points, slabs, budget, parity):
    pts = sorted(points)
    n = len(pts)
    slab_list = [(int(s[0]), int(s[1])) for s in slabs]
    k = len(slab_list)

    def separated(i, j, active):
        xi, xj = pts[i], pts[j]
        for l, r in active:
            if xi < l and r < xj:
                return True
        return False

    initial = []
    for i in range(n):
        row = []
        for j in range(i + 1, n):
            row.append(separated(i, j, slab_list))
        initial.append(row)

    answer = 0
    max_size = min(budget, k)
    for size in range(0, max_size + 1):
        if size % 2 != parity:
            continue
        for idxs in itertools.combinations(range(k), size):
            removed = set(idxs)
            active = [slab_list[j] for j in range(k) if j not in removed]
            for i in range(n):
                for j in range(i + 1, n):
                    if initial[i][j - i - 1] and not separated(i, j, active):
                        answer += 1
    return answer

def gen_small(rng):
    cases = [
        ([], [], 0, 0),
        ([], [[0, 1]], 2, 1),
        ([5], [], 0, 0),
        ([5], [[0, 10]], 2, 0),
        ([1, 1, 2], [], 1, 1),
        ([1, 2, 3], [[1, 3]], 1, 1),
        ([0, 10, 20], [[5, 15]], 1, 1),
        ([0, 10], [[0, 10]], 1, 1),
        ([0, 10], [[5, 5]], 1, 1),
        ([0, 10], [[5, 5]], 0, 0),
        ([0, 10], [[5, 5]], 0, 1),
        ([0, 10, 20], [[5, 15]], 1, 1),
        ([0, 10, 20], [[5, 15]], 1, 0),
        ([0, 10, 20], [[5, 15]], 2, 0),
        ([0, 10, 20], [[5, 15], [6, 14]], 2, 0),
        ([0, 10, 20], [[5, 15], [6, 14]], 1, 1),
        ([0, 10, 20], [[5, 15], [6, 14]], 2, 1),
        ([0, 10, 20], [[5, 15], [6, 14]], 1, 0),
        ([0, 10, 20], [[5, 15], [6, 14]], 2, 1),
        ([0, 10, 20], [[4, 16]], 1, 1),
        ([0, 10, 20], [[4, 16]], 1, 0),
        ([0, 10, 20], [[4, 16]], 2, 1),
        ([0, 10, 20], [[4, 16]], 2, 0),
        ([0, 10, 20], [[4, 16], [5, 15]], 2, 0),
        ([0, 10, 20], [[4, 16], [5, 15]], 1, 1),
        ([0, 10, 20], [[4, 16], [5, 15]], 2, 1),
        ([0, 10, 20], [[4, 16], [5, 15]], 2, 0),
        ([0, 10, 20], [[4, 16], [5, 15]], 1, 0),
    ]
    for _ in range(8):
        n = rng.randint(0, 5)
        k = rng.randint(0, 4)
        budget = rng.randint(0, 2)
        parity = rng.randint(0, 1)
        pts = [rng.randint(0, 5) for _ in range(n)]
        slabs = []
        for _ in range(k):
            l = rng.randint(0, 6)
            r = l + rng.randint(0, 3)
            slabs.append([l, r])
        cases.append((pts, slabs, budget, parity))
    return cases

def gen_large(rng):
    pts = list(range(2000))
    slabs = []
    for _ in range(2000):
        l = rng.randrange(0, 2000)
        r = l + rng.randrange(0, 100)
        slabs.append([l, r])
    return [
        (pts, slabs, 2, 0),
        (pts, slabs, 2, 1),
        (pts, slabs, 1, 0),
    ]
