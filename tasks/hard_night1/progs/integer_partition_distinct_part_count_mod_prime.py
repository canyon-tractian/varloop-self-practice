SPEC = '''
integer_partition_distinct_part_count_mod_prime(n, prime, residue, max_part)

Count the partitions of the integer n into distinct positive parts, where every part is at most max_part, and the number of parts is congruent to residue modulo prime. Return the number of such partitions modulo prime.

Rules:
- n is an integer with 0 <= n <= 200.
- prime is a prime integer with 2 <= prime <= 97.
- residue is an integer with 0 <= residue < prime.
- max_part is an integer with 1 <= max_part <= 200.
- A partition uses each allowed part value at most once.
- The empty partition of n = 0 has 0 parts and is valid only when residue == 0.
- The returned value is an integer in the range [0, prime - 1].

Input size limits:
- The largest cases have n = 200, prime in {89, 97}, and max_part = 200.
- A correct solution must handle all three largest cases in about one second total.

Worked example:
integer_partition_distinct_part_count_mod_prime(5, 3, 2, 4) == 2

Explanation: the valid distinct-part partitions of 5 using parts at most 4 are {1, 4} and {2, 3}. Both have 2 parts, and 2 is congruent to residue 2 modulo prime, so the count modulo 3 is 2.
'''

ENTRY = "integer_partition_distinct_part_count_mod_prime"

def brute(n, prime, residue, max_part):
    from itertools import combinations
    count = 0
    for size in range(0, n + 1):
        for combo in combinations(range(1, max_part + 1), size):
            if sum(combo) == n and (size % prime) == residue:
                count = (count + 1) % prime
    return count

def gen_small(rng):
    tuples = [
        (0, 2, 0, 1),
        (0, 2, 1, 1),
        (0, 3, 2, 5),
        (0, 5, 4, 7),
        (1, 2, 0, 1),
        (1, 2, 1, 1),
        (1, 3, 0, 1),
        (1, 3, 1, 1),
        (1, 7, 6, 3),
        (2, 2, 0, 1),
        (2, 2, 0, 2),
        (2, 2, 1, 2),
        (2, 3, 0, 2),
        (2, 3, 1, 2),
        (2, 3, 2, 2),
        (3, 2, 0, 1),
        (3, 2, 0, 3),
        (3, 2, 1, 3),
        (3, 3, 0, 3),
        (3, 3, 1, 3),
        (3, 3, 2, 3),
        (4, 2, 0, 4),
        (4, 2, 1, 4),
        (4, 3, 0, 4),
        (4, 3, 1, 4),
        (4, 3, 2, 4),
        (5, 3, 2, 4),
        (5, 5, 1, 5),
        (6, 3, 0, 6),
        (6, 5, 2, 6),
        (7, 2, 1, 7),
        (8, 3, 1, 8),
        (9, 5, 4, 9),
        (10, 7, 3, 10),
    ]
    return tuples

def gen_large(rng):
    return [
        (200, 97, 0, 200),
        (200, 97, 96, 200),
        (200, 89, 7, 200),
    ]
