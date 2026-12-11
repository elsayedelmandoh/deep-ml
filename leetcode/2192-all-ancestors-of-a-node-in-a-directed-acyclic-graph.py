class Solution:
    def getAncestors(self, n: int, edges: List[List[int]]) -> List[List[int]]:
        # Step 1: Represent the graph using an adjacency list
        graph = defaultdict(list)
        in_degree = [0] * n
        for u, v in edges:
            graph[u].append(v)
            in_degree[v] += 1
        
        # Step 2: Perform topological sort using Kahn's algorithm (BFS approach)
        topo_order = []
        queue = deque([i for i in range(n) if in_degree[i] == 0])
        while queue:
            node = queue.popleft()
            topo_order.append(node)
            for neighbor in graph[node]:
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)
        
        # Step 3: Initialize ancestors list and perform DFS to find ancestors
        ancestors = [set() for _ in range(n)]
        for node in topo_order:
            for neighbor in graph[node]:
                ancestors[neighbor].update(ancestors[node])
                ancestors[neighbor].add(node)
        
        # Step 4: Sort ancestors in ascending order and convert to list
        result = [sorted(list(ancestor_set)) for ancestor_set in ancestors]
        
        return result