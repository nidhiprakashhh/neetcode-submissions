class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        full_sum = n * (n + 1) // 2
        
        return full_sum - sum(nums)