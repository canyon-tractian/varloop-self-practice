SPEC = '''
grid_path_count_forbidden_turn(n, m, forbidden)

Count paths from the top-left corner of an n by m grid to the bottom-right corner.
A path uses exactly n moves 'R' and m moves 'D'. The path is the sequence of moves
from start to finish. Return the number of move sequences that do NOT contain the
given forbidden string as a consecutive substring of moves.

Rules:
- n and m are positive integers.
- forbidden is a string of length 3 over the alphabet {'R', 'D'}.
- Moves are only 'R' and 'D'; no other moves are allowed.
- The count is the exact integer number of valid move sequences.
- Limits: 1 <= n, m <= 1000. The solution must handle the largest sizes in about one second.
- Return only the integer count.

Worked example:
grid_path_count_forbidden_turn(2, 2, 'RDR') returns 4.
The valid sequences are 'RRDD', 'RDDR', 'DRRD', and 'DDRR'.
'''

ENTRY = "grid_path_count_forbidden_turn"

def brute(n, m, forbidden):
    count = 0
    seq = []

    def rec(r, d):
        nonlocal count
        if r == 0 and d == 0:
            s = ''.join(seq)
            if forbidden not in s:
                count += 1
            return
        if r > 0:
            seq.append('R')
            rec(r - 1, d)
            seq.pop()
        if d > 0:
            seq.append('D')
            rec(r, d - 1)
            seq.pop()

    rec(n, m)
    return count

def gen_small(rng):
    return [
        (1, 1, 'RRR'),
        (1, 1, 'RDR'),
        (1, 1, 'DDD'),
        (1, 2, 'RDR'),
        (2, 1, 'RDR'),
        (1, 3, 'RRR'),
        (3, 1, 'DDD'),
        (2, 2, 'RDR'),
        (2, 2, 'RRR'),
        (2, 2, 'DRD'),
        (2, 2, 'RRD'),
        (2, 2, 'DRR'),
        (2, 2, 'DDR'),
        (2, 2, 'RDD'),
        (2, 3, 'RDR'),
        (3, 2, 'DRD'),
        (3, 3, 'RDR'),
        (3, 3, 'RRD'),
        (3, 3, 'DRD'),
        (3, 3, 'DDD'),
        (2, 2, 'RRD'),
        (2, 2, 'DDR'),
        (2, 2, 'RDD'),
        (2, 2, 'DRR'),
        (2, 2, 'RDR'),
        (2, 2, 'DRD'),
        (1, 4, 'RDR'),
        (4, 1, 'RDR'),
        (2, 2, 'RRR'),
        (2, 2, 'DDD'),
    ]

def gen_large(rng):
    return [
        (1000, 1000, 'RDR'),
        (1000, 999, 'DRD'),
        (999, 1000, 'RRD'),
    ]
