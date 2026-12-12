import itertools

SPEC = '''
minimum_max_latency_flow_with_graded_priority_edges(n, edges, demand, source, sink)

Directed network flow problem.

- Nodes are integers 0..n-1.
- edges is a list of triples (u, v, lats). There is at most one edge between any ordered pair of nodes.
- lats is a nondecreasing list of integers. lats[i] is the latency incurred by the (i+1)-th packet that uses edge (u, v). The edge can carry at most len(lats) packets.
- demand is a list of packet priorities. A smaller integer means higher priority. The length of demand is the number of packets that must be routed from source to sink.
- Each packet is assigned to a simple path from source to sink. If k packets use an edge, and the packet is the j-th among them in priority order (higher priority first; ties are ordered arbitrarily), its latency on that edge is lats[j-1]. Its total latency is the sum of latencies over the edges on its path.
- Let H be the minimum priority value in demand. Return the minimum possible maximum total latency among packets whose priority equals H.
- If demand is empty, return 0. If no highest-priority packet can be routed from source to sink, return -1.
- Return an integer latency.

Input size limits: n <= 120, m <= 280, len(demand) <= 120, len(lats) <= 121, latency values <= 1000. The solution must handle the largest sizes in about a second.

Worked example:
minimum_max_latency_flow_with_graded_priority_edges(2, [(0, 1, [1, 2, 3])], [5, 5], 0, 1)
returns 2: two packets use the only edge; they have the same priority, so they occupy positions 1 and 2 and incur latencies 1 and 2; the maximum latency of the highest-priority packets is 2.
'''

ENTRY = "minimum_max_latency_flow_with_graded_priority_edges"

def brute(n, edges, demand, source, sink):
    adj = [[] for _ in range(n)]
    edge_index = {}
    for i, (u, v, lats) in enumerate(edges):
        adj[u].append((v, i))
        edge_index[(u, v)] = i

    paths = []

    def dfs(u, path, seen):
        if u == sink:
            paths.append(tuple(path))
            return
        for v, _ in adj[u]:
            if v not in seen:
                seen.add(v)
                path.append(v)
                dfs(v, path, seen)
                path.pop()
                seen.remove(v)

    dfs(source, [source], {source})

    if not demand:
        return 0
    if not paths:
        return -1

    h = min(demand)
    best = None

    for assignment in itertools.product(range(len(paths)), repeat=len(demand)):
        edge_packets = [[] for _ in edges]
        for packet_id, path_id in enumerate(assignment):
            path = paths[path_id]
            for a, b in zip(path, path[1:]):
                edge_packets[edge_index[(a, b)]].append(packet_id)

        packet_latency = [0] * len(demand)
        valid = True
        for i, (u, v, lats) in enumerate(edges):
            packets = edge_packets[i]
            k = len(packets)
            if k > len(lats):
                valid = False
                break
            ordered = sorted(packets, key=lambda p: demand[p])
            for position, packet_id in enumerate(ordered, start=1):
                packet_latency[packet_id] += lats[position - 1]

        if not valid:
            continue

        values = [packet_latency[p] for p, pr in enumerate(demand) if pr == h]
        if not values:
            continue
        value = max(values)
        if best is None or value < best:
            best = value

    return -1 if best is None else best

def gen_small(rng):
    base = [
        (2, [(0, 1, [5])], [1], 0, 1),
        (2, [(0, 1, [1, 2])], [], 0, 1),
        (2, [], [1], 0, 1),
        (3, [(0, 1, [2]), (1, 2, [3])], [7], 0, 2),
        (2, [(0, 1, [1, 2, 3])], [5, 5], 0, 1),
        (2, [(0, 1, [100, 100, 100])], [1, 2], 0, 1),
        (3, [(0, 1, [4, 4]), (1, 2, [1]), (0, 2, [9])], [2, 1], 0, 2),
        (4, [(0, 1, [1]), (1, 3, [1]), (0, 2, [5]), (2, 3, [5])], [1, 2], 0, 3),
        (3, [(0, 1, [2, 2]), (1, 2, [2, 2]), (0, 2, [1])], [3, 3, 3], 0, 2),
        (2, [(0, 1, [7])], [9, 9, 9], 0, 1),
        (3, [(0, 1, [1]), (1, 2, [1]), (0, 2, [1])], [1, 2, 3], 0, 2),
        (4, [(0, 1, [1, 1, 1]), (1, 2, [1, 1, 1]), (2, 3, [1, 1, 1]), (0, 3, [10])], [2, 1, 2], 0, 3),
    ]
    tuples = list(base)
    while len(tuples) < 30:
        n = rng.randint(2, 4)
        raw_edges = []
        for u in range(n):
            for v in range(n):
                if u != v and rng.random() < 0.35:
                    raw_edges.append((u, v))
        demand = [rng.randint(1, 3) for _ in range(rng.randint(1, 3))]
        length = len(demand) + 1
        edges = []
        for u, v in raw_edges:
            current = rng.randint(1, 10)
            lats = []
            for _ in range(length):
                if rng.random() < 0.6:
                    current += rng.randint(0, 5)
                lats.append(current)
            edges.append((u, v, lats))
        tuples.append((n, edges, demand, 0, n - 1))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 120
        edge_set = set()
        for i in range(n - 1):
            edge_set.add((i, i + 1))
        while len(edge_set) < 280:
            u = rng.randrange(n)
            v = rng.randrange(n)
            if u != v:
                edge_set.add((u, v))
        demand = [rng.choice([1, 2, 3]) for _ in range(120)]
        length = len(demand) + 1
        edges = []
        for u, v in edge_set:
            current = rng.randint(1, 20)
            lats = []
            for _ in range(length):
                if rng.random() < 0.5:
                    current += rng.randint(0, 10)
                lats.append(current)
            edges.append((u, v, lats))
        tuples.append((n, edges, demand, 0, n - 1))
    return tuples
