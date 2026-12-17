"""2192. All Ancestors of a Node in a Directed Acyclic Graph
LeetCode - Medium

You are given a positive integer n representing the number of nodes of a Directed Acyclic Graph (DAG). The nodes are numbered from 0 to n - 1 (inclusive).

You are also given a 2D integer array edges, where edges[i] = [fromi, toi] denotes that there is a unidirectional edge from fromi to toi in the graph.

Return a list answer, where answer[i] is the list of ancestors of the ith node, sorted in ascending order.

A node u is an ancestor of another node v if u can reach v via a set of edges.

Example 1:

Input: n = 8, edgeList = [[0,3],[0,4],[1,3],[2,4],[2,7],[3,5],[3,6],[3,7],[4,6]]
Output: [[],[],[],[0,1],[0,2],[0,1,3],[0,1,2,3,4],[0,1,2,3]]
Explanation:
The above diagram represents the input graph.
- Nodes 0, 1, and 2 do not have any ancestors.
- Node 3 has two ancestors 0 and 1.
- Node 4 has two ancestors 0 and 2.
- Node 5 has three ancestors 0, 1, and 3.
- Node 6 has five ancestors 0, 1, 2, 3, and 4.
- Node 7 has four ancestors 0, 1, 2, and 3.
Example 2:

Input: n = 5, edgeList = [[0,1],[0,2],[0,3],[0,4],[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]]
Output: [[],[0],[0,1],[0,1,2],[0,1,2,3]]
Explanation:
The above diagram represents the input graph.
- Node 0 does not have any ancestor.
- Node 1 has one ancestor 0.
- Node 2 has two ancestors 0 and 1.
- Node 3 has three ancestors 0, 1, and 2.
- Node 4 has four ancestors 0, 1, 2, and 3.

Constraints:

1 <= n <= 1000
0 <= edges.length <= min(2000, n * (n - 1) / 2)
edges[i].length == 2
0 <= fromi, toi <= n - 1
fromi != toi
There are no duplicate edges.
The graph is directed and acyclic.

Approach:

1. **Graph Representation**:
   - Represent the graph using an adjacency list. This allows us to easily traverse the graph.

2. **Topological Sort**:
   - Perform a topological sort on the graph. This ensures that we process each node only after all its ancestors have been processed.

3. **DFS to Find Ancestors**:
   - For each node in topological order, perform a DFS to find all its ancestors. Maintain a set of ancestors for each node and propagate this information to its children.

4. **Sort Ancestors**:
   - After collecting all ancestors for each node, sort them in ascending order as required.

Explanation:

1. **Graph Representation**:
   - We use a `defaultdict` of lists to represent the adjacency list of the graph. The `in_degree` array keeps track of the in-degrees of the nodes.

2. **Topological Sort**:
   - We use Kahn's algorithm (BFS) to perform a topological sort. This ensures that we process each node only after all its ancestors have been processed.

3. **Finding Ancestors Using DFS**:
   - For each node in topological order, we propagate the ancestors to its children. This ensures that each node accumulates the ancestors from all its predecessors.

4. **Sorting Ancestors**:
   - After collecting the ancestors for each node, we convert the sets to sorted lists as required by the problem statement.
"""
from typing import List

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
