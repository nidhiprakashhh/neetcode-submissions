class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        # 3 loops - treat array as hashmap by using its indexes
        # in the worst case, res can be len(nums) + 1 since we are
        # looking for min val. So we check for presence of that range
        # using indices to rep the values and vals to indicate yes or no

        # First loop - change all negative values to a neutral value - 0
        # since they don't matter to us or affect our result in any way
        # instead we will use negative values to indicate that that idx
        # value is present in the array
        # second loop - to indicate presence of values by making value 
        # negative if idx equivalent value exists while retaining org
        # val. If its alr 0, can't make negative so use len(nums) + 1 as
        # default value
        # third loop - to find and return rea

        for i in range(len(nums)):
            if nums[i] < 0:
                nums[i] = 0

        for i in range(len(nums)):
            val = abs(nums[i])
            if 1 <= val <= len(nums):
                if nums[val - 1] > 0:
                    nums[val - 1] *= -1
                elif nums[val - 1] == 0:
                    nums[val - 1] = -1 * (len(nums) + 1)

        for i in range(1, len(nums) + 1):
            if nums[i - 1] >= 0:
                return i
        return len(nums) + 1


