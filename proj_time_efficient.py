import heapq
import random

def debug_print(*args, printing=0):
    if printing == 1:
        [print(i, end="") for i in args]
        print("")

def read_graph(filename):
    with open(filename, "r") as f:
        n, m = map(int, f.readline().split())
        edges = [[] for _ in range(n + 1)]
        for _ in range(m):
            u, v, w = map(int, f.readline().split())
            edges[u].append((v, w))
            edges[v].append((u, w)) 
    return n, edges

def prim_mst(nodes, edges):
    if not nodes:
        return 0

    start = next(iter(nodes))
    visited = {start}
    heap = []

    for v, w in edges[start]:
        if v in nodes:
            heapq.heappush(heap, (w, start, v))

    total_cost = 0

    while heap and len(visited) < len(nodes):
        w, u, v = heapq.heappop(heap)
        if v not in visited:
            visited.add(v)
            total_cost += w
            for nxt, nw in edges[v]:
                if nxt in nodes and nxt not in visited:
                    heapq.heappush(heap, (nw, v, nxt))

    return total_cost

mst_cache = {}

def h_mst(current_node, unvisited, edges, start):
    nodes = set(unvisited)
    nodes.add(start)

    key = frozenset(nodes)

    if key in mst_cache:
        return mst_cache[key]

    h = prim_mst(nodes, edges)
    mst_cache[key] = h

    return h

def a_star_tsp(n, edges, start=1):
    global mst_cache
    mst_cache = {}  

    unvisited = set(range(1, n + 1))
    unvisited.remove(start)

    pq = []

    initial_h = h_mst(start, unvisited, edges, start)
    heapq.heappush(pq, (initial_h, 0, start, [start], unvisited))

    while pq:
        f, g, current, path, remaining = heapq.heappop(pq)

        if not remaining:
            for v, w in edges[current]:
                if v == start:
                    return path + [start], g + w
            continue

        for nxt, w in edges[current]:
            if nxt in remaining:
                new_remaining = remaining.copy()
                new_remaining.remove(nxt)

                g_new = g + w
                f_new = g_new + h_mst(nxt, new_remaining, edges, start)

                heapq.heappush(
                    pq,
                    (f_new, g_new, nxt, path + [nxt], new_remaining)
                )

    return None, float("inf")

def generate_test_graph(filename, n=20, max_weight=100):
    edges = []
    for i in range(1, n + 1):
        for j in range(i + 1, n + 1):
            w = random.randint(1, max_weight)
            edges.append((i, j, w))

    with open(filename, "w") as f:
        f.write(f"{n} {len(edges)}\n")
        for u, v, w in edges:
            f.write(f"{u} {v} {w}\n")

if __name__ == "__main__":
    filename = "graph.txt"
    # generate_test_graph(filename, n=20, max_weight=50)

    n, edges = read_graph(filename)
    cycle, cost = a_star_tsp(n, edges, start=1)

    print("\n=== Result ===")
    print("TSP Cycle:", cycle)
    print("Total Cost:", cost)
