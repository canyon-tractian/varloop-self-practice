import random

SPEC = '''
alternating_picking_xor_color_game_value(piles)

Input:
- piles is a list of piles.
- Each pile is a list of tokens.
- Each token is a tuple (value, color), where value is a nonnegative integer and color is 0 or 1.

Rules:
- Two players alternately choose a nonempty pile and remove one token from it.
- Player 1 moves first and wants to maximize the final value.
- Player 2 moves second and wants to minimize the final value.
- Let the pick sequence be t_1, t_2, ..., t_n, where t_i is the token picked on move i.
- Pair consecutive picked tokens: (t_1, t_2), (t_3, t_4), and so on. If n is odd, the last token is unpaired and contributes 0.
- For a pair (a, b), if color(a) == color(b), the pair contributes value(a) XOR value(b); otherwise the pair contributes 0.
- The result is the XOR of the contributions of all pairs.
- Return the optimal result as an integer.

Limits:
- Up to 150 piles.
- Up to 150 tokens in a pile.
- Up to 22,500 tokens total.
- Token values are nonnegative integers up to 2^31 - 1.
- The solution must handle the largest inputs in about a second.

Worked example:
Input: piles = [[(1, 0), (2, 0), (3, 0), (4, 0)]]
Output: 4
Reason: all tokens have color 0, so every consecutive pair contributes value(a) XOR value(b); the result is 1 XOR 2 XOR 3 XOR 4 = 4.
'''

ENTRY = "alternating_picking_xor_color_game_value"

def brute(piles):
    def pairing_result(seq):
        result = 0
        for i in range(0, len(seq) - 1, 2):
            a, b = seq[i], seq[i + 1]
            if a[1] == b[1]:
                result ^= a[0] ^ b[0]
        return result

    def game(state, seq, player):
        if all(len(pile) == 0 for pile in state):
            return pairing_result(seq)
        if player == 1:
            best = None
            for i, pile in enumerate(state):
                for j in range(len(pile)):
                    token = pile[j]
                    new_state = [list(p) for p in state]
                    new_state[i].pop(j)
                    value = game(new_state, seq + [token], 2)
                    if best is None or value > best:
                        best = value
            return best
        else:
            best = None
            for i, pile in enumerate(state):
                for j in range(len(pile)):
                    token = pile[j]
                    new_state = [list(p) for p in state]
                    new_state[i].pop(j)
                    value = game(new_state, seq + [token], 1)
                    if best is None or value < best:
                        best = value
            return best

    return game([list(pile) for pile in piles], [], 1)

def gen_small(rng):
    cases = [
        ([],),
        ([[]],),
        ([[], []],),
        ([[(0, 0)]],),
        ([[(7, 1)]],),
        ([[(1, 0), (1, 0)]],),
        ([[(1, 0), (2, 1)]],),
        ([[(1, 0), (2, 0)]],),
        ([[(1, 0), (2, 0), (3, 1)]],),
        ([[(1, 0), (2, 0), (3, 1), (4, 1)]],),
        ([[(5, 0)], [(5, 0)]],),
        ([[(5, 0)], [(6, 1)]],),
        ([[(9, 1), (9, 1)]],),
        ([[(0, 1), (0, 1), (0, 1)]],),
        ([[(2, 0), (3, 0), (4, 0), (5, 0)]],),
        ([[(1, 1), (2, 1), (3, 1), (4, 1)]],),
        ([[(1, 0), (2, 1), (3, 0), (4, 1)]],),
        ([[(8, 0), (8, 1), (8, 0), (8, 1)]],),
        ([[(1, 0), (2, 0), (3, 0), (4, 0), (5, 0)]],),
    ]
    while len(cases) < 30:
        n_piles = rng.randint(1, 3)
        remaining = rng.randint(0, 4)
        piles = []
        for _ in range(n_piles):
            if remaining == 0:
                piles.append([])
                continue
            k = rng.randint(0, remaining)
            remaining -= k
            piles.append([(rng.randint(0, 15), rng.randint(0, 1)) for _ in range(k)])
        cases.append((piles,))
    return cases[:30]

def gen_large(rng):
    cases = []
    for _ in range(3):
        piles = [
            [(rng.randint(0, 2 ** 31 - 1), 0) for _ in range(150)]
            for _ in range(150)
        ]
        cases.append((piles,))
    return cases
