import random
import itertools

SPEC = '''
poset_linear_extension_counter(matrix, p)

Given a transitive n x n comparison matrix `matrix`, where matrix[i][j] is 1 if element i must precede element j and 0 otherwise, and the diagonal is 0, count the number of linear extensions of the induced poset modulo p.

Return an integer in the range [0, p - 1].

Input limits: 0 <= n <= 18; p is a positive integer modulus. The matrix is transitive and acyclic. For n = 18 the exact count can be enormous, so compute it modulo p.

Example: matrix = [[0, 1], [0, 0]], p = 5 returns 1, because the only linear extension is [0, 1].
'''

ENTRY = "poset_linear_extension_counter"

def brute(matrix, p):
    n = len(matrix)
    count = 0
    for perm in itertools.permutations(range(n)):
        pos = [0] * n
        for idx, i in enumerate(perm):
            pos[i] = idx
        ok = True
        for i in range(n):
            for j in range(n):
                if matrix[i][j] and not (pos[i] < pos[j]):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            count += 1
    return count % p

def gen_small(rng):
    tuples = [
        ([], 5),
        ([[0]], 7),
        ([[0, 0], [0, 0]], 3),
        ([[0, 1], [0, 0]], 5),
        ([[0, 1, 1], [0, 0, 1], [0, 0, 0]], 4),
        ([[0, 1, 1], [0, 0, 0], [0, 0, 0]], 6),
        ([[0, 1, 0], [0, 0, 1], [0, 0, 0]], 5),
        ([[0, 1, 0], [0, 0, 0], [0, 0, 0]], 9),
        ([[0, 1, 1], [0, 0, 1], [0, 0, 0]], 2),
        ([[0, 1, 0], [0, 0, 1], [0, 0, 0]], 2),
        ([[0, 1, 1], [0, 0, 0], [0, 0, 0]], 2),
        ([[0, 1, 1], [0, 0, 1], [0, 0, 0]], 3),
        ([[0, 1, 0], [0, 0, 0], [0, 0, 0]], 2),
        ([[0, 1, 1], [0, 0, 0], [0, 0, 0]], 3),
        ([[0, 1, 1], [0, 0, 1], [0, 0, 0]], 5),
        ([[0, 1, 1, 1], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]], 4),
        ([[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0]], 5),
        ([[0, 1, 1, 1], [0, 0, 0, 1], [0, 0, 0, 1], [0, 0, 0, 0]], 3),
        ([[0, 1, 1, 1], [0, 0, 0, 1], [0, 0, 0, 1], [0, 0, 0, 0]], 7),
        ([[0, 1, 0, 1], [0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0]], 5),
    ]
    while len(tuples) < 25:
        n = rng.randint(0, 5)
        if n == 0:
            mat = []
        else:
            perm = list(range(n))
            rng.shuffle(perm)
            pos = [0] * n
            for rank, i in enumerate(perm):
                pos[i] = rank
            mat = [[0 for _ in range(n)] for _ in range(n)]
            for i in range(n):
                for j in range(n):
                    if i != j and pos[i] < pos[j] and rng.random() < 0.35:
                        mat[i][j] = 1
            for k in range(n):
                for i in range(n):
                    if mat[i][k]:
                        for j in range(n):
                            if mat[k][j]:
                                mat[i][j] = 1
        p = rng.choice([2, 3, 5, 7, 10, 97, 1000])
        tuples.append((mat, p))
    return tuples

def gen_large(rng):
    result = []
    for _ in range(3):
        n = 18
        perm = list(range(n))
        rng.shuffle(perm)
        pos = [0] * n
        for rank, i in enumerate(perm):
            pos[i] = rank
        mat = [[0 for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for j in range(n):
                if i != j and pos[i] < pos[j] and rng.random() < 0.25:
                    mat[i][j] = 1
        for k in range(n):
            for i in range(n):
                if mat[i][k]:
                    for j in range(n):
                        if mat[k][j]:
                            mat[i][j] = 1
        p = rng.choice([1000003, 998244353, 2])
        result.append((mat, p))
    return result
