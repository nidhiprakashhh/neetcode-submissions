class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        # n ^ n = 0
        # n ^ 0 = n
        # order doesn't matter for xor
        n = len(nums)
        xorr = n
        for i in range(n):
            xorr ^= i ^ nums[i] # XORing everything together

        return xorr
