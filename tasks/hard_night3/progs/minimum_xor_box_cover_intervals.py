import random
import itertools

SPEC = '''
minimum_xor_box_cover_intervals(intervals, boxes)

You are given integer intervals and candidate integer boxes.

intervals is a list of tuples (l, r, endpoint_parity, interior_parity), where
l <= r, endpoint_parity and interior_parity are 0 or 1.

boxes is a list of tuples (l, r, value), where l <= r and value is a
nonnegative integer.

A box covers an integer point x iff l <= x <= r.

For an interval I = (l, r, endpoint_parity, interior_parity):
- left_xor(I) is the xor of the values of boxes that cover l.
- right_xor(I) is the xor of the values of boxes that cover r.
- endpoint_xor(I) is left_xor(I) xor right_xor(I).
- If there are integer points strictly between l and r, let C be the set of
  values of boxes that cover every integer point strictly between l and r.
  interior_min(I) is min(C) if C is nonempty, otherwise 0.
  If there are no integer points strictly between l and r, interior_min(I) is 0.
- I is satisfied iff endpoint_xor(I) % 2 == endpoint_parity and
  interior_min(I) % 2 == interior_parity.

Choose a minimum-size subset S of boxes such that every interval is
satisfied. Return (len(S), sorted list of indices of boxes in S). If no
subset works, return (-1, []).

Limits: 0 <= len(intervals) <= 120, 0 <= len(boxes) <= 160, coordinates are
integers from 0 to 10^9, values are integers from 0 to 2^31 - 1, and parities
are 0 or 1. A solution must handle the largest inputs in about one second.

Worked example:
intervals = [(0, 2, 1, 0)]
boxes = [(0, 0, 1), (2, 2, 0)]
left_xor = 1, right_xor = 0, endpoint_xor = 1, so endpoint parity is 1.
The only interior integer point is 1, and no chosen box covers it, so
interior_min = 0, parity 0. The minimum choice is box 0.
Return (1, [0]).
'''

ENTRY = "minimum_xor_box_cover_intervals"


def brute(intervals, boxes):
    n = len(boxes)

    def covers(box, x):
        return box[0] <= x <= box[1]

    def feasible(chosen):
        chosen_boxes = [boxes[i] for i in chosen]
        for interval in intervals:
            l, r, ep, ip = interval
            left = 0
            right = 0
            for box in chosen_boxes:
                if covers(box, l):
                    left ^= box[2]
                if covers(box, r):
                    right ^= box[2]
            if (left ^ right) % 2 != ep:
                return False
            interior_min = 0
            if l + 1 < r:
                candidates = []
                for box in chosen_boxes:
                    ok = True
                    for x in range(l + 1, r):
                        if not covers(box, x):
                            ok = False
                            break
                    if ok:
                        candidates.append(box[2])
                interior_min = min(candidates) if candidates else 0
            if interior_min % 2 != ip:
                return False
        return True

    for size in range(0, n + 1):
        for idxs in itertools.combinations(range(n), size):
            if feasible(idxs):
                return (size, list(idxs))
    return (-1, [])


def gen_small(rng):
    fixed = [
        ([], []),
        ([(0, 0, 0, 0)], []),
        ([(0, 0, 1, 0)], []),
        ([(0, 0, 0, 1)], []),
        ([(0, 0, 0, 0)], [(0, 0, 5)]),
        ([(0, 2, 1, 0)], [(0, 0, 1), (2, 2, 0)]),
        ([(0, 2, 0, 0)], [(0, 2, 3)]),
        ([(0, 2, 1, 1)], [(0, 2, 3)]),
        ([(1, 1, 0, 0)], [(0, 2, 7)]),
        ([(0, 1, 1, 0)], [(0, 1, 1)]),
        ([(0, 1, 0, 0)], [(0, 1, 1)]),
        ([(0, 3, 1, 1)], [(0, 3, 2), (1, 2, 3)]),
        ([(0, 3, 0, 0)], [(0, 3, 2), (1, 2, 3)]),
        ([(0, 4, 1, 1), (1, 3, 0, 1)], [(0, 4, 1), (1, 3, 2), (2, 2, 3)]),
        ([(0, 0, 0, 0), (5, 5, 0, 0)], [(0, 5, 9)]),
        ([(0, 5, 1, 1)], [(0, 5, 1), (0, 5, 2), (0, 5, 3)]),
    ]
    out = list(fixed)
    while len(out) < 28:
        m = rng.randint(0, 5)
        k = rng.randint(0, 3)
        boxes = []
        for _ in range(m):
            l = rng.randint(0, 4)
            r = l + rng.randint(0, 2)
            boxes.append((l, r, rng.randint(0, 7)))
        intervals = []
        for _ in range(k):
            l = rng.randint(0, 4)
            r = l + rng.randint(0, 3)
            intervals.append((l, r, rng.randint(0, 1), rng.randint(0, 1)))
        out.append((intervals, boxes))
    return out


def gen_large(rng):
    out = []
    for _ in range(3):
        boxes = []
        for _ in range(160):
            l = rng.randint(0, 10**9)
            r = l + rng.randint(0, 10**6)
            boxes.append((l, r, rng.randint(0, 2**31 - 1)))
        intervals = []
        for _ in range(120):
            l = rng.randint(0, 10**9)
            r = l + rng.randint(0, 10**6)
            intervals.append((l, r, rng.randint(0, 1), rng.randint(0, 1)))
        out.append((intervals, boxes))
    return out
