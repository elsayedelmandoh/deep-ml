"""1791. Find Center of Star Graph
LeetCode - Easy

There is an undirected star graph consisting of n nodes labeled from 1 to n. A star graph is a graph where there is one center node and exactly n - 1 edges that connect the center node with every other node.

You are given a 2D integer array edges where each edges[i] = [ui, vi] indicates that there is an edge between the nodes ui and vi. Return the center of the given star graph.

Example 1:

Input: edges = [[1,2],[2,3],[4,2]]
Output: 2
Explanation: As shown in the figure above, node 2 is connected to every other node, so 2 is the center.
Example 2:

Input: edges = [[1,2],[5,1],[1,3],[1,4]]
Output: 1

Constraints:

3 <= n <= 105
edges.length == n - 1
edges[i].length == 2
1 <= ui, vi <= n
ui != vi
The given edges represent a valid star graph.

1. Look at the first two edges.

2. The common node between these two edges will be the center of the star graph.

To find the center of a star graph, you can leverage the properties of the star graph itself. A star graph has one central node that is connected to all other nodes, and every other node is connected only to this central node. Thus, in the given list of edges, the central node will appear in every edge.

Explanation

1. **Get the Nodes of the First Two Edges**:
   - We look at the first two edges in the list. For the first edge, we get the nodes `u1` and `v1`. For the second edge, we get the nodes `u2` and `v2`.

2. **Find the Common Node**:
   - Since the center node must be connected to all other nodes, it will be one of the nodes in both of these edges.
   - We check if `u1` (one of the nodes from the first edge) is equal to either `u2` or `v2` (the nodes from the second edge).
   - If it is, `u1` is the center node.
   - Otherwise, `v1` (the other node from the first edge) must be the center node.
"""
from typing import List

class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        # Get the nodes of the first two edges
        u1, v1 = edges[0]
        u2, v2 = edges[1]
        
        # The center node will be the common node between these two edges
        if u1 == u2 or u1 == v2:
            return u1
        return v1
