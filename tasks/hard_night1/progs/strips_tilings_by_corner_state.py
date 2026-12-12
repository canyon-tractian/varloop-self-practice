SPEC = '''
strips_tilings_by_corner_state(width, length, patterns, prime) -> int

Count tilings of a width by length grid (width = number of rows, length = number of columns) using only the allowed tile shapes, subject to a corner rule, and return the count modulo prime.

Input rules:
- 1 <= width <= 3.
- 1 <= length <= 2000.
- 1 <= len(patterns) <= 4.
- prime is a prime number between 2 and 2000000000.
- Each pattern is a tuple of distinct offsets (dr, dc), with dr >= 0, dc >= 0, min dr = 0, min dc = 0.
- Each pattern has bounding-box height <= width, bounding-box width <= 2, and size between 1 and 3.
- Patterns are distinct. Tiles may be translated only, never rotated or reflected.
- A placement at top-left cell (r, c) occupies cells (r + dr, c + dc) for every (dr, dc) in the pattern. It must fit inside the grid.
- A tiling covers every cell exactly once.

Corner rule:
- The four corner cells are (0, 0), (0, length - 1), (width - 1, 0), and (width - 1, length - 1).
- For a placement covering a corner, the local cell corresponding to that corner of the placement's bounding box must be present in the pattern:
  - top-left corner: local cell (0, 0)
  - top-right corner: local cell (0, max_dc)
  - bottom-left corner: local cell (max_dr, 0)
  - bottom-right corner: local cell (max_dr, max_dc)
- If width or length is 1, a cell may be named by multiple corners; then all corresponding local cells must be present.

Return value:
- The number of tilings satisfying the corner rule, modulo prime.

Limits:
- The largest inputs have width = 3, length = 2000, four patterns, and a large prime. A correct solution must handle all three such inputs in about a second.

Worked example:
strips_tilings_by_corner_state(1, 2, [((0, 0), (0, 1))], 1000000007) == 1
Reason: the single horizontal domino covers both cells, fits, and satisfies the corner rule.
'''

ENTRY = "strips_tilings_by_corner_state"

def brute(width, length, patterns, prime):
    w = width
    n = length

    pats = []
    for pat in patterns:
        cells = tuple(pat)
        max_dr = max(r for r, c in cells)
        max_dc = max(c for r, c in cells)
        pats.append((cells, max_dr, max_dc))

    placements = []
    for cells, max_dr, max_dc in pats:
        for r in range(0, w - max_dr + 1):
            for c in range(0, n - max_dc + 1):
                gcells = tuple((r + dr, c + dc) for dr, dc in cells)
                placements.append((gcells, cells, max_dr, max_dc))

    corner_names = {}
    if w > 0 and n > 0:
        for name, cell in (("TL", (0, 0)), ("TR", (0, n - 1)), ("BL", (w - 1, 0)), ("BR", (w - 1, n - 1))):
            corner_names.setdefault(cell, []).append(name)

    def local_for(name, max_dr, max_dc):
        if name == "TL":
            return (0, 0)
        if name == "TR":
            return (0, max_dc)
        if name == "BL":
            return (max_dr, 0)
        return (max_dr, max_dc)

    def placement_ok(pl):
        gcells, cells, max_dr, max_dc = pl
        for cell in gcells:
            if cell in corner_names:
                for name in corner_names[cell]:
                    if local_for(name, max_dr, max_dc) not in cells:
                        return False
        return True

    placements = [pl for pl in placements if placement_ok(pl)]

    by_cell = {}
    for pl in placements:
        for cell in pl[0]:
            by_cell.setdefault(cell, []).append(pl)

    cells_all = [(r, c) for r in range(w) for c in range(n)]
    occupied = set()
    count = [0]

    def rec():
        target = None
        for cell in cells_all:
            if cell not in occupied:
                target = cell
                break
        if target is None:
            count[0] = (count[0] + 1) % prime
            return
        for pl in by_cell.get(target, ()):
            gcells = pl[0]
            if any(cell in occupied for cell in gcells):
                continue
            for cell in gcells:
                occupied.add(cell)
            rec()
            for cell in gcells:
                occupied.remove(cell)

    rec()
    return count[0]

def gen_small(rng):
    S = ((0, 0),)
    H = ((0, 0), (0, 1))
    V = ((0, 0), (1, 0))
    T = ((0, 0), (1, 0), (2, 0))
    L = ((0, 0), (1, 0), (0, 1))
    return [
        (1, 1, [S], 1000000007),
        (1, 1, [H], 1000000007),
        (1, 2, [H], 1000000007),
        (1, 2, [S], 1000000007),
        (1, 2, [S, H], 1000000007),
        (1, 3, [S], 1000000007),
        (1, 3, [H], 1000000007),
        (1, 3, [S, H], 1000000007),
        (1, 4, [H], 1000000007),
        (1, 4, [S, H], 1000000007),
        (2, 1, [V], 1000000007),
        (2, 1, [S], 1000000007),
        (2, 1, [H], 1000000007),
        (2, 2, [S], 1000000007),
        (2, 2, [V], 1000000007),
        (2, 2, [H], 1000000007),
        (2, 2, [V, H], 1000000007),
        (2, 2, [L], 1000000007),
        (2, 3, [S, H], 1000000007),
        (2, 2, [S, V], 1000000007),
        (3, 1, [T], 1000000007),
        (3, 1, [S], 1000000007),
        (3, 1, [V], 1000000007),
        (2, 2, [S, H, V], 2),
        (1, 2, [H], 2),
        (2, 2, [S, H, V], 3),
        (1, 1, [S], 2),
        (2, 1, [V], 2),
        (3, 1, [T], 3),
        (2, 2, [L], 1000000007),
    ]

def gen_large(rng):
    H = ((0, 0), (0, 1))
    V = ((0, 0), (1, 0))
    T = ((0, 0), (1, 0), (2, 0))
    L = ((0, 0), (1, 0), (0, 1))
    return [
        (3, 2000, [H, V, T], 1000000007),
        (3, 2000, [H, V], 998244353),
        (3, 2000, [H, V, T, L], 1000000007),
    ]
