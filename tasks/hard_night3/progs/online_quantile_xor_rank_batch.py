import math

SPEC = '''
online_quantile_xor_rank_batch(initial_items, operations, queries)

Maintain a dynamic multiset of weighted items and answer weighted quantiles under an XOR-rank order.

Definitions:
- xor_rank(v) is the number of 1 bits in the binary representation of v.
- key(v) = (xor_rank(v), v). Items are ordered by key(v).
- total weight W is the sum of all item weights.
- For a quantile query ["quantile", p], where p is an integer from 0 to 1000, target = ceil(p * W / 1000). Find the smallest value v such that the total weight of items with key(x) <= key(v) is at least target. Return v. If the multiset is empty, return None.

Arguments:
- initial_items: list of [value, weight]. value is an integer from 0 to 4095. weight is an integer from 1 to 100.
- operations: list of operation lists.
  - ["insert", position, value, weight] inserts an item at 0-based position, where 0 <= position <= current length.
  - ["delete", position] removes the item at 0-based position.
  - All operations are valid for the current state.
- queries: list of query lists. Each query is ["quantile", p] with p an integer from 0 to 1000.

Return:
- A list containing one result per query, in query order.

Limits:
- len(initial_items) <= 3000.
- len(operations) <= 60000.
- len(queries) <= 60000.
- value is from 0 to 4095, weight is from 1 to 100, p is from 0 to 1000.
- A correct solution must handle the largest allowed sizes in about a second.

Worked example:
initial_items = [[1, 1], [2, 1], [3, 1]]
operations = []
queries = [["quantile", 500]]
W = 3, target = ceil(500 * 3 / 1000) = 2.
key(1) = (1, 1), key(2) = (1, 2), key(3) = (2, 3).
Cumulative weight by key: after 1 it is 1, after 2 it is 2, after 3 it is 3.
The smallest v with cumulative weight >= 2 is 2.
Return [2].
'''

ENTRY = "online_quantile_xor_rank_batch"


def brute(initial_items, operations, queries):
    items = [(int(value), int(weight)) for value, weight in initial_items]

    for op in operations:
        if op[0] == "insert":
            _, position, value, weight = op
            items.insert(int(position), (int(value), int(weight)))
        elif op[0] == "delete":
            _, position = op
            del items[int(position)]
        else:
            raise ValueError("unknown operation")

    results = []
    for query in queries:
        if query[0] != "quantile":
            raise ValueError("unknown query")
        p = int(query[1])
        if not items:
            results.append(None)
            continue
        total = sum(weight for _, weight in items)
        target = math.ceil(p * total / 1000)
        ordered = sorted(items, key=lambda item: (bin(item[0]).count("1"), item[0]))
        acc = 0
        answer = None
        for value, weight in ordered:
            acc += weight
            if acc >= target:
                answer = value
                break
        results.append(answer)
    return results


def gen_small(rng):
    small = [
        ([], [], [["quantile", 500]]),
        ([[5, 3]], [], [["quantile", 0], ["quantile", 500], ["quantile", 1000]]),
        ([[7, 2], [7, 3]], [], [["quantile", 400], ["quantile", 500], ["quantile", 1000]]),
        ([[1, 1], [2, 1], [3, 1]], [], [["quantile", 500]]),
        ([[10, 5], [20, 5]], [], [["quantile", 0]]),
        ([[10, 5], [20, 5]], [], [["quantile", 1000]]),
        ([[8, 1]], [["insert", 0, 4, 2]], [["quantile", 1000]]),
        ([[8, 1], [4, 2]], [["delete", 0]], [["quantile", 1000]]),
        ([[4, 1]], [["insert", 1, 9, 1]], [["quantile", 500]]),
        ([[1, 1]], [["delete", 0]], [["quantile", 500]]),
        ([[0, 100], [4095, 1]], [], [["quantile", 99], ["quantile", 100]]),
        ([], [["insert", 0, 6, 2], ["insert", 1, 6, 3]], [["quantile", 500]]),
        ([[3, 1], [5, 1], [6, 1]], [], [["quantile", 500]]),
        ([[1, 10]], [], [["quantile", 1], ["quantile", 999]]),
        ([[2, 1], [4, 1]], [["insert", 1, 3, 1], ["delete", 0]], [["quantile", 500]]),
        ([[0, 5], [1, 5]], [], [["quantile", 500]]),
        ([[4095, 1], [0, 100]], [], [["quantile", 1000]]),
        ([[1, 1], [2, 1], [3, 1]], [["delete", 1]], [["quantile", 500]]),
        ([[5, 1], [6, 1]], [["delete", 1], ["insert", 1, 7, 1]], [["quantile", 1000]]),
        ([[9, 1], [9, 9]], [], [["quantile", 100]]),
        ([[1, 1], [2, 1]], [], [["quantile", 50], ["quantile", 51]]),
        ([[10, 1]], [], [["quantile", 250], ["quantile", 750]]),
        ([[1, 1], [2, 1]], [["delete", 0], ["insert", 0, 3, 1]], [["quantile", 1000]]),
        ([[7, 100]], [], [["quantile", 999]]),
        ([[8, 2], [12, 2]], [], [["quantile", 500]]),
        ([[100, 1], [1, 1]], [], [["quantile", 0]]),
        ([[4, 3], [4, 1], [8, 2]], [], [["quantile", 750]]),
        ([[15, 1], [14, 1], [13, 1]], [], [["quantile", 500]]),
        ([[0, 1], [4095, 1], [2048, 1]], [], [["quantile", 333], ["quantile", 666]]),
    ]
    return small


def gen_large(rng):
    tuples = []
    for _ in range(3):
        initial = [[rng.randrange(4096), rng.randint(1, 100)] for _ in range(2500)]
        length = len(initial)
        operations = []
        for _ in range(55000):
            if length == 0 or rng.random() < 0.5:
                position = rng.randrange(length + 1)
                operations.append(["insert", position, rng.randrange(4096), rng.randint(1, 100)])
                length += 1
            else:
                position = rng.randrange(length)
                operations.append(["delete", position])
                length -= 1
        queries = [["quantile", rng.randrange(0, 1001)] for _ in range(55000)]
        tuples.append((initial, operations, queries))
    return tuples
