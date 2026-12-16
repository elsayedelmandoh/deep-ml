class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        # Get the nodes of the first two edges
        u1, v1 = edges[0]
        u2, v2 = edges[1]
        
        # The center node will be the common node between these two edges
        if u1 == u2 or u1 == v2:
            return u1
        return v1