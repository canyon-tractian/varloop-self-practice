import random

SPEC = '''
count_noncrossing_partitions_by_boundary_parity(n, target)

Count noncrossing partitions of the ordered items 1..n whose block-boundary parity matches target.

Definitions:
- A partition is a set of disjoint nonempty blocks whose union is {1,...,n}.
- For a block B, let lo(B)=min(B) and hi(B)=max(B). Its boundary parity is p(B)=(hi(B)-lo(B)) mod 2.
- The XOR of a partition is the XOR of p(B) over all blocks B.
- Two blocks A and B cross if there exist a1<a2 in A and b1<b2 in B such that a1<b1<a2<b2 or b1<a1<b2<a2. A partition is noncrossing if no two blocks cross.
- target is a nonnegative integer. If target is not 0 or 1, return 0. Otherwise return the number of noncrossing partitions whose XOR equals target.

Limits: 0 <= n <= 18 and target is a nonnegative integer. A correct solution must handle n=18 in about a second.

Worked example: count_noncrossing_partitions_by_boundary_parity(3, 0) == 3 and count_noncrossing_partitions_by_boundary_parity(3, 1) == 2.
'''

ENTRY = "count_noncrossing_partitions_by_boundary_parity"


def _blocks_cross(A, B):
    for a1 in A:
        for a2 in A:
            if a2 <= a1:
                continue
            for b1 in B:
                for b2 in B:
                    if b2 <= b1:
                        continue
                    if a1 < b1 < a2 < b2:
                        return True
                    if b1 < a1 < b2 < a2:
                        return True
    return False


def _noncrossing(blocks):
    for i in range(len(blocks)):
        for j in range(i + 1, len(blocks)):
            if _blocks_cross(blocks[i], blocks[j]):
                return False
    return True


def brute(n, target):
    if target not in (0, 1):
        return 0

    items = list(range(1, n + 1))
    count = 0

    def rec(remaining, blocks):
        nonlocal count
        if not remaining:
            if _noncrossing(blocks):
                xor = 0
                for block in blocks:
                    xor ^= (max(block) - min(block)) & 1
                if xor == target:
                    count += 1
            return

        first = remaining[0]
        for i in range(len(blocks)):
            blocks[i].append(first)
            rec(remaining[1:], blocks)
            blocks[i].pop()

        blocks.append([first])
        rec(remaining[1:], blocks)
        blocks.pop()

    rec(items, [])
    return count


def gen_small(rng):
    tuples = []
    for n in range(0, 11):
        tuples.append((n, 0))
        tuples.append((n, 1))
    tuples.extend([
        (3, 2),
        (4, 3),
        (5, 7),
        (6, 5),
        (7, 9),
        (8, 4),
        (9, 6),
        (10, 8),
    ])
    return tuples


def gen_large(rng):
    return [(18, 0), (18, 1), (18, 2)]
