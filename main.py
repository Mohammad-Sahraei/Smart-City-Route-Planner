from graph import SmartCityGraph

def read_input_from_user():
    alpha, beta = map(float, input("Enter alpha and beta: ").split())
    n, m, k = map(int, input("Enter n (nodes), m (edges), k (top traffic count): ").split())
    g = SmartCityGraph(alpha, beta, k)
    
    print(f"Enter {m} edges (u v d t dir):")
    for _ in range(m):
        u, v, d, t, dir = map(int, input().split())
        g.add_edge(u, v, d, t, dir)
    
    print("Enter commands (empty line to finish):")
    queries = []
    while True:
        line = input().strip()
        if not line:
            break
        queries.append(line)
    return g, queries

def process_queries(graph, queries):
    for q in queries:
        parts = q.strip().split()
        cmd = parts[0]

        if cmd == "PATH":
            a, b = int(parts[1]), int(parts[2])
            path, cost = graph.dijkstra(a, b, weight_type="combined")
            if path:
                print(" ".join(map(str, path)), int(cost))
            else:
                print("No path")

        elif cmd == "PATH_DISTANCE":
            a, b = int(parts[1]), int(parts[2])
            path, cost = graph.dijkstra(a, b, weight_type="distance")
            if path:
                print(" ".join(map(str, path)), int(cost))
            else:
                print("No path")

        elif cmd == "PATH_TRAFFIC":
            a, b = int(parts[1]), int(parts[2])
            path, cost = graph.dijkstra(a, b, weight_type="traffic")
            if path:
                print(" ".join(map(str, path)), int(cost))
            else:
                print("No path")

        elif cmd == "PATH_LIMIT":
            a, b, limit = int(parts[1]), int(parts[2]), int(parts[3])
            path, cost = graph.dijkstra(a, b, weight_type="combined", limit=limit)
            if path:
                print(" ".join(map(str, path)), int(cost))
            else:
                print("No path")

        elif cmd == "UPDATE_TRAFFIC":
            u, v, new_traffic = int(parts[1]), int(parts[2]), int(parts[3])
            graph.update_traffic(u, v, new_traffic)

        elif cmd == "BLOCK":
            u, v = int(parts[1]), int(parts[2])
            graph.block_edge(u, v)

        elif cmd == "UNBLOCK":
            u, v = int(parts[1]), int(parts[2])
            graph.unblock_edge(u, v)

        elif cmd == "TOP_TRAFFIC":
            top_k = int(parts[1])
            top = graph.top_traffic(top_k)
            for u, v, t in top:
                print(f"({u}, {v}, {t})")

        elif cmd == "IS_REACHABLE":
            a, b = int(parts[1]), int(parts[2])
            print("YES" if graph.is_reachable(a, b) else "NO")

        elif cmd == "SHOW_CITY":
            graph.show_city()

        else:
            print(f"Unknown command: {cmd}")

if __name__ == "__main__":
    graph, queries = read_input_from_user()
    process_queries(graph, queries)