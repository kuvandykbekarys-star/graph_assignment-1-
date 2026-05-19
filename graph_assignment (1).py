import heapq
from collections import deque


class Graph:
    def __init__(self):
        self.adj = {}

    def add_vertex(self, v):
        if v not in self.adj:
            self.adj[v] = []

    def add_edge(self, v, w, weight):
        self.add_vertex(v)
        self.add_vertex(w)
        self.adj[v].append((w, weight))
        self.adj[w].append((v, weight))

    def print_adjacency_list(self):
        print("Adjacency List:")
        for vertex in sorted(self.adj):
            neighbors = ", ".join(f"{nb}({wt})" for nb, wt in sorted(self.adj[vertex]))
            print(f"  {vertex} -> [{neighbors}]")

    def dfs(self, start):
        visited = set()
        result = []

        def helper(v):
            visited.add(v)
            result.append(v)
            for nb, _ in sorted(self.adj[v]):
                if nb not in visited:
                    helper(nb)

        helper(start)
        print(f"\nDFS from {start}: {' -> '.join(result)}")

    def bfs(self, start):
        visited = set([start])
        queue = deque([start])
        result = []

        while queue:
            v = queue.popleft()
            result.append(v)
            for nb, _ in sorted(self.adj[v]):
                if nb not in visited:
                    visited.add(nb)
                    queue.append(nb)

        print(f"BFS from {start}: {' -> '.join(result)}")

    def dijkstra(self, source):
        dist = {v: float('inf') for v in self.adj}
        prev = {v: None for v in self.adj}
        dist[source] = 0
        heap = [(0, source)]
        visited = set()

        while heap:
            d, u = heapq.heappop(heap)
            if u in visited:
                continue
            visited.add(u)
            for nb, w in self.adj[u]:
                if nb not in visited and d + w < dist[nb]:
                    dist[nb] = d + w
                    prev[nb] = u
                    heapq.heappush(heap, (dist[nb], nb))

        print(f"\nDijkstra shortest paths from {source}:")
        for v in sorted(dist):
            if v == source:
                continue
            path = []
            cur = v
            while cur:
                path.append(cur)
                cur = prev[cur]
            path.reverse()
            print(f"  to {v}: distance = {dist[v]}, path = {' -> '.join(path)}")


g = Graph()

vertices = ["A", "B", "C", "D", "E", "F", "G"]
for v in vertices:
    g.add_vertex(v)

edges = [
    ("A", "B", 13),
    ("A", "G", 7),
    ("A", "F", 15),
    ("B", "C", 10),
    ("F", "C", 12),
    ("F", "G", 3),
    ("C", "D", 11),
    ("D", "E", 2),
    ("E", "F", 9),
]

for v, w, wt in edges:
    g.add_edge(v, w, wt)

g.print_adjacency_list()

g.dfs("E")
g.bfs("E")

print("\nReport answer: BFS is better for shortest path in unweighted graphs")
print("because it explores nodes level by level, so the first time it")
print("reaches a node it guarantees the minimum number of edges.")

g.dijkstra("G")
