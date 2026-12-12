SPEC = '''
path_game_xor_winner_region(n, values, moves)

Return the number of vertices i in range(n) from which the player to move has a forced win.

Input:
- n is a nonnegative integer.
- values is a list of length n containing only 0 and 1.
- moves is a list of length n. moves[i] contains distinct integers j with 0 <= j < i. Thus the directed graph is acyclic.
- The total number of edges sum(len(moves[i]) for i in range(n)) is at most 1600.
- n is at most 800.

Game rule:
- A position is (i, acc), where i is the current vertex and acc is the current XOR of values of vertices that have been left. Initially acc = 0.
- From (i, acc), the player to move chooses j in moves[i]. The move contributes values[i] to the XOR, so new_acc = acc xor values[i].
- If new_acc == 1, the player who made the move wins immediately.
- Otherwise the turn passes to (j, new_acc).
- If i has no moves and acc != 1, the player to move loses.

Count i such that (i, 0) is winning for the player to move.

Example:
path_game_xor_winner_region(3, [1, 0, 1], [[], [0], [0, 1]]) == 2

The solution must handle n = 800 with about 1600 edges in about one second.
'''

ENTRY = "path_game_xor_winner_region"

def brute(n, values, moves):
    def win(i, acc):
        if not moves[i]:
            return False
        for j in moves[i]:
            new_acc = acc ^ values[i]
            if new_acc == 1:
                return True
            if not win(j, new_acc):
                return True
        return False

    return sum(1 for i in range(n) if win(i, 0))

def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [0], [[]]),
        (1, [1], [[]]),
        (2, [0, 0], [[], [0]]),
        (2, [1, 0], [[], [0]]),
        (2, [0, 1], [[], [0]]),
        (2, [1, 1], [[], [0]]),
        (3, [1, 0, 1], [[], [0], [0, 1]]),
        (3, [0, 0, 0], [[], [0], [0, 1]]),
        (3, [1, 1, 1], [[], [0], [0, 1]]),
        (4, [0, 1, 0, 1], [[], [0], [0, 1], [0, 1, 2]]),
        (4, [1, 1, 1, 1], [[], [0], [0, 1], [0, 1, 2]]),
        (4, [0, 0, 0, 0], [[], [0], [0, 1], [0, 1, 2]]),
        (5, [1, 0, 1, 0, 1], [[], [0], [0, 1], [0, 1, 2], [0, 1, 2, 3]]),
        (5, [0, 1, 0, 1, 0], [[], [0], [0, 1], [0, 1, 2], [0, 1, 2, 3]]),
        (5, [1, 1, 0, 0, 1], [[], [0], [0, 1], [0, 1, 2], [0, 1, 2, 3]]),
        (6, [0, 0, 0, 0, 0, 0], [[], [0], [0, 1], [0, 1, 2], [0, 1, 2, 3], [0, 1, 2, 3, 4]]),
        (6, [1, 1, 1, 1, 1, 1], [[], [0], [0, 1], [0, 1, 2], [0, 1, 2, 3], [0, 1, 2, 3, 4]]),
        (6, [1, 0, 1, 0, 1, 0], [[], [0], [0, 1], [0, 1, 2], [0, 1, 2, 3], [0, 1, 2, 3, 4]]),
        (6, [0, 1, 0, 1, 0, 1], [[], [0], [0, 1], [0, 1, 2], [0, 1, 2, 3], [0, 1, 2, 3, 4]]),
        (3, [0, 1, 0], [[], [0], [1]]),
        (4, [1, 0, 1, 0], [[], [0], [1], [2]]),
        (4, [0, 1, 0, 1], [[], [0], [1], [2]]),
        (5, [1, 0, 1, 0, 1], [[], [0], [1], [2], [3]]),
        (5, [0, 1, 0, 1, 0], [[], [0], [1], [2], [3]]),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        values = [rng.randint(0, 1) for _ in range(n)]
        moves = []
        for i in range(n):
            k = rng.randint(0, min(i, 2))
            moves.append(list(rng.sample(range(i), k)))
        cases.append((n, values, moves))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 800
        values = [rng.randint(0, 1) for _ in range(n)]
        moves = [[] for _ in range(n)]
        for i in range(n):
            if i == 0:
                moves[i] = []
            elif i == 1:
                moves[i] = [0]
            else:
                moves[i] = [i - 1, i - 2]
        cases.append((n, values, moves))
    return cases
