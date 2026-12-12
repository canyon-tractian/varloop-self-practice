import random

SPEC = '''
online_knapsack_dual_price_hiding(items, budgets, slack)

items is a list of [weight, profit] pairs. budgets is a list of nonnegative integers revealed in an adversarial order. slack is a float in [0, 1].

ratio r_i = profit_i / weight_i.

Fractional knapsack value F(b): sort items by decreasing ratio; take whole items while they fit in budget b, and take a fraction of the next item if it does not. If b is at least the total weight, F(b) is the sum of all profits.

Policy P(b, lambda): scan items in the given order; accept item i iff r_i >= lambda and current_weight + weight_i <= b; otherwise skip it. Return the sum of accepted profits.

The policy is competitive for budget b when P(b, lambda) >= (1 - slack) * F(b).

Return True iff there exists a dual price lambda >= 0 such that, for every budget b in budgets, P(b, lambda) >= (1 - slack) * F(b). Otherwise return False.

Input limits: 0 <= len(items), len(budgets) <= 1200; 1 <= weight <= 10^6; 0 <= profit <= 10^6; 0 <= budget <= 10^9; 0 <= slack <= 1. The solution must handle the largest sizes in about a second.

Worked example: items=[[2, 10], [1, 6]], budgets=[2], slack=0.5. F(2)=11.0: take item 2 profit 6 and half of item 1 profit 5. With lambda=0, P(2, 0)=10.0 because only item 1 fits. Since 10.0 >= (1 - 0.5) * 11.0 = 5.5, return True.
'''

ENTRY = "online_knapsack_dual_price_hiding"


def brute(items, budgets, slack):
    def fractional_value(b):
        if b <= 0:
            return 0.0
        total_weight = sum(w for w, p in items)
        if b >= total_weight:
            return float(sum(p for w, p in items))
        arr = [(p / w, w, p) for w, p in items]
        arr.sort(key=lambda x: -x[0])
        remaining = float(b)
        value = 0.0
        for r, w, p in arr:
            if w <= remaining:
                remaining -= w
                value += p
            else:
                value += p * (remaining / w)
                remaining = 0.0
                break
        return value

    def policy_profit(b, lam):
        current = 0
        profit = 0.0
        for w, p in items:
            if p / w >= lam and current + w <= b:
                current += w
                profit += p
        return profit

    candidates = [0.0] + [p / w for w, p in items] + [float("inf")]
    eps = 1e-9
    for lam in candidates:
        ok = True
        for b in budgets:
            required = (1.0 - slack) * fractional_value(b)
            if policy_profit(b, lam) + eps < required:
                ok = False
                break
        if ok:
            return True
    return False


def gen_small(rng):
    cases = [
        ([], [], 0.0),
        ([], [5], 0.5),
        ([[1, 10]], [0], 0.0),
        ([[1, 10]], [1], 0.0),
        ([[1, 10]], [1], 1.0),
        ([[2, 10], [1, 6]], [2], 0.5),
        ([[2, 10], [1, 6]], [2], 0.0),
        ([[2, 10], [1, 6]], [3], 0.0),
        ([[1, 5], [1, 5]], [1], 0.0),
        ([[1, 5], [1, 5]], [1], 0.5),
        ([[2, 10], [2, 10]], [2], 0.0),
        ([[3, 10], [1, 4]], [2], 0.0),
        ([[3, 10], [1, 4]], [2], 0.5),
        ([[1, 0], [1, 10]], [1], 0.0),
        ([[1, 10], [1, 0]], [1], 0.0),
        ([[5, 10], [1, 1]], [5], 0.0),
        ([[5, 10], [1, 1]], [6], 0.0),
        ([[2, 1], [2, 1], [2, 1]], [4], 0.0),
        ([[2, 1], [2, 1], [2, 1]], [3], 0.0),
        ([[1, 100], [1, 1]], [1], 0.0),
        ([[1, 100], [1, 1]], [1], 0.99),
        ([[4, 100], [1, 10]], [4], 0.0),
        ([[4, 100], [1, 10]], [4], 0.5),
        ([[4, 100], [1, 10]], [3], 0.0),
        ([[4, 100], [1, 10]], [3], 0.8),
        ([[4, 100], [1, 10]], [3], 0.9),
    ]
    for _ in range(12):
        n = rng.randint(0, 4)
        m = rng.randint(0, 3)
        items = [[rng.randint(1, 3), rng.randint(0, 10)] for _ in range(n)]
        budgets = [rng.randint(0, 6) for _ in range(m)]
        slack = rng.choice([0.0, 0.5, 1.0])
        cases.append((items, budgets, slack))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1200
        m = 1200
        items = [[rng.randint(1, 10), rng.randint(0, 100)] for _ in range(n)]
        total_weight = sum(w for w, p in items)
        budgets = [rng.randint(0, total_weight) for _ in range(m)]
        slack = rng.choice([0.0, 0.5, 0.9])
        cases.append((items, budgets, slack))
    return cases
