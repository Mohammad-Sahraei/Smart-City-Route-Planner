import heapq
import math
import time
import networkx as nx
import matplotlib.pyplot as plt

class SmartCityGraph:
    def __init__(self, alpha, beta, k):
        self.alpha = alpha
        self.beta = beta
        self.k = k
        self.edges = {} 
        self.graph = {}  
        self._original_distance = {}  # remembers distances of blocked edges

    def add_edge(self, u, v, distance, traffic, direction):
        self.edges[(u, v)] = [distance, traffic, direction]
        if u not in self.graph:
            self.graph[u] = []
        self.graph[u].append(v)
        if direction == 1: 
            self.edges[(v, u)] = [distance, traffic, direction]
            if v not in self.graph:
                self.graph[v] = []
            self.graph[v].append(u)

    def update_traffic(self, u, v, new_traffic):
        if (u, v) in self.edges:
            self.edges[(u, v)][1] = new_traffic

    def auto_update_traffic(self):
        for key in self.edges:
            distance, traffic, direction = self.edges[key]
            new_traffic = int((math.sin(time.time()) + 1) * traffic)
            self.edges[key][1] = new_traffic

    def block_edge(self, u, v):
        if (u, v) in self.edges:
            if self.edges[(u, v)][0] != float('inf'):
                self._original_distance[(u, v)] = self.edges[(u, v)][0]
            self.edges[(u, v)][0] = float('inf')

    def unblock_edge(self, u, v, original_distance=None):
        if (u, v) in self.edges:
            if original_distance is None:
                original_distance = self._original_distance.pop((u, v), None)
            if original_distance is not None:
                self.edges[(u, v)][0] = original_distance

    def dijkstra(self, start, end, weight_type="combined", limit=None):
        queue = [(0, start, [])]
        visited = set()
        while queue:
            cost, node, path = heapq.heappop(queue)
            if node in visited:
                continue
            visited.add(node)
            path = path + [node]
            if node == end:
                return path, cost
            for neighbor in self.graph.get(node, []):
                if neighbor in visited:
                    continue
                dist, traf, _ = self.edges.get((node, neighbor), (float('inf'), float('inf'), 0))
                if dist == float('inf'):
                    continue
                if weight_type == "combined":
                    weight = self.alpha * dist + self.beta * traf
                elif weight_type == "distance":
                    weight = dist
                elif weight_type == "traffic":
                    weight = traf
                else:
                    weight = self.alpha * dist + self.beta * traf
                if limit is not None and traf > limit:
                    continue
                heapq.heappush(queue, (cost + weight, neighbor, path))
        return None, None

    def top_traffic(self, k):
        sorted_edges = sorted(self.edges.items(), key=lambda x: -x[1][1])
        result = []
        for ((u, v), (_, t, _)) in sorted_edges[:k]:
            result.append((u, v, t))
        return result

    def is_reachable(self, a, b):
        visited = set()
        stack = [a]
        while stack:
            node = stack.pop()
            if node == b:
                return True
            if node not in visited:
                visited.add(node)
                stack.extend(self.graph.get(node, []))
        return False

    def show_city(self):
        G = nx.DiGraph()
        for (u, v), (d, t, _) in self.edges.items():
            G.add_edge(u, v, label=f'd={d}, t={t}')
        pos = nx.spring_layout(G)
        labels = nx.get_edge_attributes(G, 'label')
        nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=600, font_weight='bold')
        nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
        plt.title("Smart City Graph")
        plt.show()
