SPEC = '''
count_binary_mask_paths_avoiding_conflict_patterns(grid, forbidden)

You are given a finite rectangular grid of binary masks. grid is a nonempty list of n lists, each list has m integers, and every integer is a 3-bit mask in the range 0..7. n and m are between 1 and 80 inclusive.

A path starts at cell (0, 0), ends at cell (n - 1, m - 1), and moves only one step to the right or one step down. The mask sequence of a path is the list of grid masks visited from start to end.

forbidden is a list of forbidden local mask patterns. Each pattern is a list of masks of length 2 or 3, with entries in 0..7. A path is invalid exactly when some forbidden pattern appears as a consecutive subsequence of the path's mask sequence.

Return the exact integer number of valid paths from (0, 0) to (n - 1, m - 1).

Input limits: 1 <= n, m <= 80; masks are 0..7; each forbidden pattern has length 2 or 3; there are at most 32 forbidden patterns. The largest inputs must be solved in about a second.

Worked example:
grid = [[0, 1], [2, 3]]
forbidden = [[1, 3]]
The two paths are:
- (0,0) -> (0,1) -> (1,1), mask sequence [0, 1, 3], which contains forbidden [1, 3], so it is invalid.
- (0,0) -> (1,0) -> (1,1), mask sequence [0, 2, 3], which does not contain [1, 3], so it is valid.
Return 1.
'''

ENTRY = "count_binary_mask_paths_avoiding_conflict_patterns"

def brute(grid, forbidden):
    n = len(grid)
    m = len(grid[0])
    forbidden_set = [tuple(p) for p in forbidden]
    count = 0
    stack = [(0, 0, [grid[0][0]])]
    while stack:
        i, j, seq = stack.pop()
        if i == n - 1 and j == m - 1:
            ok = True
            for p in forbidden_set:
                L = len(p)
                found = False
                for idx in range(0, len(seq) - L + 1):
                    if tuple(seq[idx:idx + L]) == p:
                        found = True
                        break
                if found:
                    ok = False
                    break
            if ok:
                count += 1
            continue
        for di, dj in ((0, 1), (1, 0)):
            ni, nj = i + di, j + dj
            if ni < n and nj < m:
                stack.append((ni, nj, seq + [grid[ni][nj]]))
    return count

def gen_small(rng):
    cases = [
        ([[0]], []),
        ([[0]], [[0, 0]]),
        ([[1]], [[1, 1]]),
        ([[0, 1]], []),
        ([[0, 1]], [[0, 1]]),
        ([[0], [1]], []),
        ([[0], [1]], [[0, 1]]),
        ([[0, 1], [2, 3]], [[1, 3]]),
        ([[0, 1], [2, 3]], []),
        ([[0, 1], [2, 3]], [[0, 1]]),
        ([[0, 0], [0, 0]], [[0, 0]]),
        ([[0, 1], [1, 0]], [[1, 0]]),
        ([[0, 1], [1, 1]], [[1, 1]]),
        ([[0, 1], [2, 3]], [[2, 3]]),
        ([[0, 1, 2], [3, 4, 5], [6, 7, 0]], [[1, 2], [4, 5]]),
        ([[0, 1, 2], [3, 4, 5], [6, 7, 0]], []),
        ([[7, 7, 7], [7, 7, 7], [7, 7, 7]], [[7, 7]]),
        ([[0, 1, 2, 3], [4, 5, 6, 7]], [[0, 1], [2, 3], [4, 5], [6, 7]]),
        ([[0, 1, 2, 3], [4, 5, 6, 7]], []),
        ([[5, 6], [7, 0]], [[5, 6], [6, 7], [7, 0]]),
    ]
    for _ in range(12):
        n = rng.randint(1, 3)
        m = rng.randint(1, 3)
        grid = [[rng.randint(0, 2) for _ in range(m)] for _ in range(n)]
        forbidden = []
        for _ in range(rng.randint(0, 2)):
            L = rng.choice([2, 3])
            forbidden.append([rng.randint(0, 2) for _ in range(L)])
        cases.append((grid, forbidden))
    return cases

def gen_large(rng):
    grid1 = [[(i * 7 + j * 3 + (i + j)) % 8 for j in range(80)] for i in range(80)]
    grid2 = [[0 for _ in range(80)] for _ in range(80)]
    grid3 = [[(i + j) % 8 for j in range(80)] for i in range(80)]
    return [
        (grid1, [[1, 2], [3, 4, 5], [6, 7]]),
        (grid2, [[0, 0], [0, 0, 0]]),
        (grid3, [[1, 2], [2, 1], [3, 4, 5]]),
    ]
