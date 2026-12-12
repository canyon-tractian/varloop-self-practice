SPEC = '''kronecker_symbol_prefix_sum_batch(n, d, queries) computes, for a positive integer n, a positive odd integer d, and a list of inclusive integer query intervals, the sum of the Jacobi/Kronecker symbol (i/d) over each interval. For odd positive d, (a/d) is the Jacobi symbol: it is 0 when gcd(a, d) > 1, otherwise it is the product of Legendre symbols of the prime factors of d with multiplicity; equivalently it is the Kronecker symbol for odd d. Return a list of integers, one per query, in the same order, where each entry is sum_{i=l}^r (i/d). Rules: 1 <= n <= 10^9; 1 <= d <= 100000 and d is odd; queries is a list of 0..5000 intervals [l, r] with 1 <= l <= r <= n; arguments are plain ints/lists/tuples; return only a list of ints. The solution must handle the largest sizes in about a second. Worked example: kronecker_symbol_prefix_sum_batch(5, 3, [[1, 4], [2, 5]]) returns [1, -1], because (1/3)=1, (2/3)=-1, (3/3)=0, (4/3)=1, (5/3)=-1, so the interval sums are 1 and -1.'''
ENTRY = "kronecker_symbol_prefix_sum_batch"

def brute(n, d, queries):
    def jacobi(a, d):
        if d == 1:
            return 1
        a = abs(a)
        if math.gcd(a, d) != 1:
            return 0
        a %= d
        result = 1
        while a:
            while a % 2 == 0:
                if d % 8 in (3, 5):
                    result = -result
                a //= 2
            if a % 4 == 3 and d % 4 == 3:
                result = -result
            a, d = d % a, a
        return result

    prefix = [0] * (n + 1)
    for i in range(1, n + 1):
        prefix[i] = prefix[i - 1] + jacobi(i, d)
    out = []
    for q in queries:
        l, r = q
        out.append(prefix[r] - prefix[l - 1])
    return out

def gen_small(rng):
    cases = [
        (1, 1, [[1, 1]]),
        (1, 3, [[1, 1]]),
        (2, 3, [[1, 2]]),
        (5, 3, [[1, 4], [2, 5]]),
        (5, 3, []),
        (7, 9, [[3, 3]]),
        (6, 1, [[1, 6]]),
        (12, 9, [[1, 12]]),
        (10, 15, [[1, 10], [4, 8]]),
        (8, 25, [[2, 7]]),
        (9, 27, [[1, 9]]),
        (11, 49, [[1, 11]]),
        (13, 81, [[1, 13]]),
        (14, 121, [[1, 14]]),
        (15, 1, [[1, 15]]),
        (20, 7, [[5, 12], [1, 20]]),
        (30, 11, [[1, 30]]),
        (40, 31, [[1, 40]]),
        (3, 5, [[1, 3], [2, 2]]),
        (4, 7, [[1, 4]]),
        (6, 13, [[2, 5]]),
        (8, 17, [[1, 8]]),
        (10, 19, [[3, 9]]),
        (12, 23, [[1, 12]]),
        (15, 29, [[2, 14]]),
        (18, 31, [[1, 18]]),
    ]
    for _ in range(12):
        n = rng.randint(1, 40)
        d = 2 * rng.randint(0, 15) + 1
        qcount = rng.randint(0, 4)
        queries = []
        for _ in range(qcount):
            l = rng.randint(1, n)
            r = rng.randint(l, n)
            queries.append([l, r])
        cases.append((n, d, queries))
    return cases

def gen_large(rng):
    cases = []
    for d in (99991, 99989, 99983):
        n = 10 ** 9
        queries = []
        for _ in range(3000):
            l = rng.randint(1, n)
            r = rng.randint(l, n)
            queries.append([l, r])
        cases.append((n, d, queries))
    return cases
