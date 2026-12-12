import itertools

SPEC = '''height_constrained_lex_kth_word(alphabet, max_depth, k, budget, mode)

Return the kth accepted word, in lexicographic order, from the set of nonempty words whose characters come from alphabet and whose length is at most max_depth.

Rules:
- alphabet is a list of 1 to 10 distinct digit characters '0'..'9', given in lexicographic order.
- max_depth is an integer from 0 to 24.
- k is a positive integer.
- mode is 'digit' or 'xor'.
- For mode 'digit', cost(word) is the sum of the integer values of the digits in word.
- For mode 'xor', cost(word) is the bitwise XOR of the integer values of the digits in word.
- A word is accepted when cost(word) <= budget.
- Lexicographic order is ordinary string order: compare characters in order; if one word is a prefix of another, the shorter word comes first.
- Return the kth accepted word, or None if fewer than k words are accepted.

Input size limits: alphabet length 1..10, max_depth 0..24, k positive, budget within the valid range for mode. The solution must handle max_depth = 24 with alphabet ['0', '1'] in about a second.

Worked example:
height_constrained_lex_kth_word(['0', '1'], 2, 3, 1, 'digit')
Accepted words are '0', '00', '01', '1', '10'. The 3rd is '01'.
'''

ENTRY = "height_constrained_lex_kth_word"

def brute(alphabet, max_depth, k, budget, mode):
    accepted = []
    for length in range(1, max_depth + 1):
        for tup in itertools.product(alphabet, repeat=length):
            word = ''.join(tup)
            if mode == 'digit':
                cost = 0
                for ch in word:
                    cost += int(ch)
            else:
                cost = 0
                for ch in word:
                    cost ^= int(ch)
            if cost <= budget:
                accepted.append(word)
    accepted.sort()
    if k < 1 or k > len(accepted):
        return None
    return accepted[k - 1]

def gen_small(rng):
    cases = [
        ([], 3, 1, 0, 'digit'),
        (['0'], 0, 1, 0, 'digit'),
        (['0'], 1, 1, 0, 'digit'),
        (['0'], 2, 2, 0, 'digit'),
        (['0', '1'], 1, 1, 0, 'digit'),
        (['0', '1'], 1, 2, 0, 'digit'),
        (['0', '1'], 2, 3, 1, 'digit'),
        (['0', '1'], 2, 5, 1, 'digit'),
        (['0', '1'], 2, 6, 1, 'digit'),
        (['0', '1'], 2, 1, 0, 'xor'),
        (['0', '1'], 2, 2, 0, 'xor'),
        (['0', '1'], 3, 4, 1, 'xor'),
        (['1'], 3, 1, 9, 'digit'),
        (['9'], 2, 1, 18, 'digit'),
        (['9', '8'], 2, 1, 15, 'xor'),
        (['0', '1', '2'], 2, 10, 5, 'digit'),
        (['0', '1', '2'], 2, 10, 15, 'xor'),
        (['2', '1', '0'], 2, 1, 0, 'digit'),
        (['0', '1'], 1, 1, 1, 'xor'),
        (['0', '1'], 3, 8, 0, 'digit'),
        (['0', '1'], 3, 8, 1, 'digit'),
        (['0', '1'], 3, 9, 1, 'digit'),
        (['0', '1'], 3, 1, 1, 'xor'),
        (['0', '1'], 3, 16, 1, 'xor'),
        (['0', '1'], 4, 20, 2, 'digit'),
    ]
    while len(cases) < 30:
        m = rng.randint(1, 3)
        alpha = sorted(rng.sample('0123456789', m))
        md = rng.randint(0, 3)
        k = rng.randint(1, 20)
        budget = rng.randint(0, 10)
        mode = rng.choice(['digit', 'xor'])
        cases.append((alpha, md, k, budget, mode))
    return cases[:30]

def gen_large(rng):
    return [
        (['0', '1'], 24, 1, 12, 'digit'),
        (['0', '1'], 24, 123456, 12, 'digit'),
        (['0', '1'], 24, 999999, 0, 'xor'),
    ]
