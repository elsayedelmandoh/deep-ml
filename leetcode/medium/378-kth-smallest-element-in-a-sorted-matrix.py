"""378. Kth Smallest Element in a Sorted Matrix
LeetCode - Medium

Given an n x n matrix whose rows and columns are each sorted in ascending order,
return the k-th smallest element in the whole matrix, counting duplicates.

Approach: flatten the matrix into one list, sort it and return the element at
index k - 1. It ignores the sorted rows and columns, which a heap or a binary
search over the value range would use, but it is short and correct.
"""

from typing import List


class Solution:
    def kthSmallest(self, matrix: List[List[int]], k: int) -> int:
        ls=[]
        
        for i in matrix:
            ls.extend(i)
            
        ls.sort()
        return ls[k-1]