from typing import List


class Solution:
    def kthSmallest(self, matrix: List[List[int]], k: int) -> int:
        ls=[]
        
        for i in matrix:
            ls.extend(i)
            
        ls.sort()
        return ls[k-1]