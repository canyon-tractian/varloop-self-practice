import itertools

SPEC = '''
fixed_parameter_bool_satisfiability_small_treewidth(num_variables, gates, query_requirements)

Decide whether a boolean circuit is satisfiable and, if so, reconstruct a satisfying assignment.

Input:
- num_variables: int n, 0 <= n <= 1500.
- gates: list of m gates, 0 <= m <= 3000. Each gate is a tuple (op, inputs), where op is one of "AND", "OR", "NOT". Gate i (0-based) has output index n + i. Inputs are indices < n + i: 0..n-1 are variables, and n + j is the output of gate j. "NOT" has exactly one input; "AND" and "OR" have exactly two inputs. The circuit is a DAG.
- query_requirements: list of q tuples (node_index, desired), 0 <= q <= 30. node_index may be a variable index 0..n-1 or a gate output index n..n+m-1. The requirement is that that node's value equals desired.
- The circuit graph (variables and gates, with an edge from each gate to each input) has treewidth at most 2.

Output:
- A tuple (sat, assignment). If the circuit satisfies all query requirements, sat is True and assignment is a list of n booleans giving the values of variables 0..n-1. Otherwise sat is False and assignment is [].

Rules:
- Return exactly one tuple.
- assignment must have length num_variables when sat is True, and length 0 otherwise.
- The solution must handle the largest allowed sizes (n = 1500, m = 3000, q = 30, treewidth <= 2) in about a second.

Worked example:
fixed_parameter_bool_satisfiability_small_treewidth(2, [("AND", [0, 1])], [(2, True)])
returns (True, [True, True]).
'''

ENTRY = "fixed_parameter_bool_satisfiability_small_treewidth"

def brute(num_variables, gates, query_requirements):
    n = num_variables
    m = len(gates)
    for assignment in itertools.product([False, True], repeat=n):
        values = list(assignment) + [False] * m
        for i, gate in enumerate(gates):
            op, inputs = gate
            if op == "NOT":
                values[n + i] = not values[inputs[0]]
            elif op == "AND":
                values[n + i] = all(values[j] for j in inputs)
            elif op == "OR":
                values[n + i] = any(values[j] for j in inputs)
            else:
                raise ValueError("unknown op")
        ok = True
        for node_index, desired in query_requirements:
            if values[node_index] != desired:
                ok = False
                break
        if ok:
            return (True, list(assignment))
    return (False, [])

def gen_small(rng):
    return [
        (0, [], []),
        (1, [], []),
        (1, [("NOT", [0])], [(1, True)]),
        (1, [("NOT", [0])], [(1, False)]),
        (2, [("AND", [0, 1])], [(2, True)]),
        (2, [("AND", [0, 1])], [(2, False)]),
        (2, [("OR", [0, 1])], [(2, True)]),
        (2, [("OR", [0, 1])], [(2, False)]),
        (2, [("AND", [0, 1])], [(2, True), (0, False)]),
        (3, [("AND", [0, 1]), ("OR", [2, 3])], [(4, True)]),
        (3, [("AND", [0, 1]), ("OR", [2, 3])], [(4, False)]),
        (3, [("AND", [0, 1]), ("OR", [2, 3])], [(3, True), (4, False)]),
        (4, [("NOT", [0]), ("AND", [1, 4])], [(5, True)]),
        (4, [("NOT", [0]), ("AND", [1, 4])], [(5, False)]),
        (2, [("AND", [0, 1]), ("NOT", [2])], [(3, True)]),
        (2, [("AND", [0, 1]), ("NOT", [2])], [(3, False)]),
        (5, [("OR", [0, 1]), ("AND", [2, 3]), ("OR", [5, 6])], [(7, True)]),
        (5, [("OR", [0, 1]), ("AND", [2, 3]), ("OR", [5, 6])], [(7, False)]),
        (3, [("AND", [0, 1]), ("AND", [2, 3])], [(4, True)]),
        (3, [("AND", [0, 1]), ("AND", [2, 3])], [(4, True), (0, False)]),
        (2, [("AND", [0, 1]), ("OR", [2, 2])], [(3, True)]),
        (2, [("AND", [0, 1]), ("OR", [2, 2])], [(3, False)]),
        (2, [], [(0, True), (1, False)]),
        (1, [("NOT", [0])], [(0, True)]),
        (1, [("NOT", [0])], [(1, False), (0, False)]),
    ]

def gen_large(rng):
    n = 1500
    results = []
    for op in ("AND", "OR", "AND"):
        gates = []
        gates.append(("NOT", [0]))
        for i in range(1, n):
            gates.append((op, [i, n + i - 1]))
        for i in range(n, 2 * n):
            gates.append(("NOT", [i]))
        queries = [(i, False) for i in range(30)]
        results.append((n, gates, queries))
    return results
