SPEC = '''
lexicographic_rank_partial_order_xor_votes(n, bucket_sizes, votes, extension)

Items are labeled 0..n-1. bucket_sizes is a list of nonnegative integers whose sum is n. Bucket j (0-based) contains the consecutive block of items from sum_{i<j} bucket_sizes[i] to sum_{i<=j} bucket_sizes[i]-1. Within a bucket, items are already ordered by increasing label. A valid extension is any permutation of 0..n-1 that preserves the relative order of items within every bucket. Lexicographic order compares extensions by their item-label sequence.

Return a tuple (rank, xor_signature):
- rank: 1-based lexicographic rank of extension among all valid extensions.
- xor_signature: xor of votes[i] for items at even 1-based positions (positions 2, 4, 6, ...) in extension. If n is odd, the last position is not included.

Input limits: 0 <= n <= 1200; len(bucket_sizes) <= 64; each bucket size >= 0; len(votes) == n; extension is a valid permutation. For the largest tests, n is about 900-1200 and brute force is impossible; a correct solution must finish all three large cases in about a second.

Worked example: n=4, bucket_sizes=[2,2], votes=[1,2,4,8], extension=[0,2,1,3]. The valid extensions in lexicographic order are [0,1,2,3], [0,2,1,3], [0,2,3,1], [2,0,1,3], [2,0,3,1], [2,3,0,1]. The given extension has rank 2. Its even positions contain items 2 and 3, so the xor signature is votes[2] xor votes[3] = 4 xor 8 = 12. Return (2, 12).
'''

ENTRY = "lexicographic_rank_partial_order_xor_votes"

def brute(n, bucket_sizes, votes, extension):
    buckets = []
    start = 0
    for s in bucket_sizes:
        buckets.append(list(range(start, start + s)))
        start += s

    extensions = []
    current = []
    index = [0] * len(buckets)

    def generate():
        if len(current) == n:
            extensions.append(tuple(current))
            return
        for j, bucket in enumerate(buckets):
            if index[j] < len(bucket):
                current.append(bucket[index[j]])
                index[j] += 1
                generate()
                index[j] -= 1
                current.pop()

    generate()
    target = tuple(extension)
    rank = 1 + sum(1 for item in extensions if item < target)
    xor_signature = 0
    for position in range(2, n + 1, 2):
        xor_signature ^= votes[target[position - 1]]
    return (rank, xor_signature)

def gen_small(rng):
    tuples = [
        (0, [], [], []),
        (1, [1], [5], [0]),
        (2, [1, 1], [1, 2], [0, 1]),
        (2, [2], [1, 2], [0, 1]),
        (3, [1, 1, 1], [7, 8, 9], [2, 0, 1]),
        (4, [2, 2], [1, 2, 4, 8], [0, 2, 1, 3]),
        (5, [2, 3], [3, 1, 4, 1, 5], [0, 2, 1, 3, 4]),
        (6, [3, 3], [0, 1, 1, 0, 1, 0], [0, 3, 1, 4, 2, 5]),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 8)
        if n == 0:
            bucket_sizes = []
        else:
            k = rng.randint(1, min(n, 3))
            cuts = sorted(rng.sample(range(1, n), k - 1)) if k > 1 else []
            bucket_sizes = []
            previous = 0
            for cut in cuts:
                bucket_sizes.append(cut - previous)
                previous = cut
            bucket_sizes.append(n - previous)
        votes = [rng.getrandbits(4) for _ in range(n)]
        buckets = []
        start = 0
        for size in bucket_sizes:
            buckets.append(list(range(start, start + size)))
            start += size
        index = [0] * len(buckets)
        extension = []
        while len(extension) < n:
            choices = [j for j, bucket in enumerate(buckets) if index[j] < len(bucket)]
            j = rng.choice(choices)
            extension.append(buckets[j][index[j]])
            index[j] += 1
        tuples.append((n, bucket_sizes, votes, extension))
    return tuples

def gen_large(rng):
    tuples = []
    for n, bucket_sizes in [(1000, [500, 500]), (900, [100] * 9), (1200, [200] * 6)]:
        votes = [rng.getrandbits(8) for _ in range(n)]
        buckets = []
        start = 0
        for size in bucket_sizes:
            buckets.append(list(range(start, start + size)))
            start += size
        index = [0] * len(buckets)
        extension = []
        while len(extension) < n:
            for j, bucket in enumerate(buckets):
                if index[j] < len(bucket):
                    extension.append(bucket[index[j]])
                    index[j] += 1
        tuples.append((n, bucket_sizes, votes, extension))
    return tuples
