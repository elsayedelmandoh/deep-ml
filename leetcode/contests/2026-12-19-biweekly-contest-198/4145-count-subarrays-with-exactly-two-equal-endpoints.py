class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        n = len(nums)
        velnoratis = nums
        distinct = len(set(velnoratis))
        return n - distinct
