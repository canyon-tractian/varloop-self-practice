SPEC = '''
minimum_profitable_stock_trades(prices, k)

Given a list of daily stock prices and an integer transaction limit k, return the maximum total profit achievable while performing at most k buy-sell transactions.

Rules:
- A transaction buys one share on an earlier day and sells it on a later day.
- Transactions are sequential: a later transaction starts after an earlier transaction ends.
- A transaction may be skipped; you are not required to use all k transactions.
- Profit of a transaction is sell_price - buy_price.
- Return the maximum possible sum of transaction profits. If no positive-profit transaction is possible, return 0.
- Prices are integers.

Input size limits:
- 0 <= len(prices) <= 100000
- 0 <= k <= 5
- 1 <= prices[i] <= 1000000000
- The solution must handle the largest inputs in about one second.

Worked example:
minimum_profitable_stock_trades([3, 1, 4, 1, 5], 2) == 7
'''

ENTRY = "minimum_profitable_stock_trades"

def brute(prices, k):
    n = len(prices)

    def rec(i, k_left, holding):
        if i == n:
            return 0
        best = rec(i + 1, k_left, holding)
        if holding is None:
            if k_left > 0:
                best = max(best, rec(i + 1, k_left, prices[i]))
        else:
            best = max(best, prices[i] - holding + rec(i + 1, k_left - 1, None))
        return best

    return rec(0, k, None)

def gen_small(rng):
    return [
        ([], 0),
        ([], 3),
        ([5], 0),
        ([5], 1),
        ([5], 2),
        ([3, 1, 4, 1, 5], 1),
        ([3, 1, 4, 1, 5], 2),
        ([3, 1, 4, 1, 5], 3),
        ([7, 6, 5, 4, 3], 2),
        ([1, 2, 3, 4, 5], 2),
        ([5, 5, 5, 5], 2),
        ([2, 1, 2, 1, 2], 2),
        ([10, 9, 8, 7, 6, 5, 4], 3),
        ([1, 9, 2, 8, 3, 7, 4], 3),
        ([4, 4, 4, 4, 4, 4], 2),
        ([1, 2, 1, 2, 1, 2], 3),
        ([100, 1, 100, 1, 100], 2),
        ([1, 100, 1, 100, 1], 2),
        ([5, 1, 5, 1, 5, 1], 3),
        ([3, 2, 1, 2, 3], 2),
        ([2, 3, 1, 4, 5], 2),
        ([5, 4, 3, 2, 1, 0], 1),
        ([0, 1, 2, 3, 4, 5, 6], 4),
        ([6, 5, 4, 3, 2, 1, 0], 4),
        ([1, 2, 3, 4, 5, 6, 7], 0),
        ([7, 6, 5, 4, 3, 2, 1], 0),
        ([9, 8, 7, 6, 5, 4, 3, 2], 2),
        ([2, 3, 4, 5, 6, 7, 8, 9], 2),
        ([5, 1, 4, 1, 5, 1, 6], 3),
        ([1, 2, 3, 4, 5, 6, 7, 8], 5),
        ([1, 2], 5),
    ]

def gen_large(rng):
    n = 100000
    random_prices = [rng.randint(1, 1000000000) for _ in range(n)]
    increasing_prices = list(range(1, n + 1))
    decreasing_prices = list(range(n, 0, -1))
    return [
        (random_prices, 5),
        (increasing_prices, 5),
        (decreasing_prices, 5),
    ]
