SPEC = '''
binary_affine_codeword_weight_under_mask_queries

Signature:
binary_affine_codeword_weight_under_mask_queries(codewords, queries)

Input:
- codewords: list of binary strings of length n, each a binary affine codeword.
- queries: list of binary strings of length n, each a mask query.
- n <= 20, len(codewords) <= 20000, len(queries) <= 20000.
- Every string contains only '0' and '1'.

Definitions:
- weight(s) = number of '1' characters in s.
- A codeword c matches a mask query m iff every position where c has '1' is also '1' in m.
- For each query, return the minimum weight of a matching codeword.
- If no codeword matches a query, return -1 for that query.

Return:
- A list of integers, one per query, in the same order as queries.

Limits:
- The largest allowed inputs (n = 20, 20000 codewords, 20000 queries) must be solved in about one second.

Worked example:
codewords = ['101', '010', '111']
queries = ['111', '101', '000']
returns [1, 2, -1]
'''

ENTRY = "binary_affine_codeword_weight_under_mask_queries"


def brute(codewords, queries):
    weights = [c.count('1') for c in codewords]
    supports = [int(c, 2) for c in codewords]
    answers = []
    for query in queries:
        mask = int(query, 2)
        best = None
        for support, weight in zip(supports, weights):
            if (support & ~mask) == 0:
                if best is None or weight < best:
                    best = weight
        answers.append(-1 if best is None else best)
    return answers


def gen_small(rng):
    return [
        ([], []),
        ([], ['0']),
        (['0'], []),
        (['0'], ['0']),
        (['1'], ['1']),
        (['1'], ['0']),
        (['1'], ['1', '0', '1']),
        (['01', '10', '11', '00'], ['11', '00', '01', '10']),
        (['101', '010', '111'], ['111', '101', '000']),
        (['000', '111'], ['111', '000']),
        (['110', '011', '101'], ['111', '000', '110']),
        (['111', '111', '000'], ['111']),
        (['100', '010', '001'], ['111', '100', '010', '001', '000']),
        (['001', '010', '100'], ['111', '001', '010', '100']),
        (['1111', '0000', '1010'], ['1111', '1010', '0000', '1100']),
        (['1111', '0000', '1110'], ['1111', '1110', '1100', '0000']),
        (['0011', '1100', '0110'], ['1111', '0011', '1100', '0000']),
        (['1000', '0100', '0010', '0001'], ['1111', '1000', '0100', '0010', '0001', '0000']),
        (['111', '110', '011', '001'], ['111', '110', '011', '001', '000']),
        (['101', '011', '110'], ['111', '101', '011', '110', '000']),
        (['0000', '1111'], ['0000', '1111']),
        (['0101', '1010', '0110'], ['1111', '0101', '1010', '0000']),
        (['111', '100', '010', '001'], ['111', '100', '010', '001', '000']),
        (['110', '011', '100', '001'], ['111', '110', '011', '100', '001', '000']),
        (['1111', '1110', '1100', '1000'], ['1111', '1110', '1100', '1000', '0000']),
    ]


def gen_large(rng):
    n = 20
    codewords = [''.join(rng.choice('01') for _ in range(n)) for _ in range(20000)]
    queries = [''.join(rng.choice('01') for _ in range(n)) for _ in range(20000)]
    return [
        (codewords, queries),
        (codewords[::2] + codewords[::2], queries[::2] + queries[::2]),
        (codewords[:10000], queries[:10000]),
    ]
