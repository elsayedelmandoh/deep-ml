class Solution:
    def minKBitFlips(self, nums: List[int], k: int) -> int:
        n = len(nums)
        flip = 0
        flipped = [0] * n
        result = 0

        for i in range(n):
            if i >= k:
                flip ^= flipped[i - k]
            
            if nums[i] == flip:
                if i + k > n:
                    return -1
                
                flip ^= 1
                result += 1
                flipped[i] = 1
    
        return result