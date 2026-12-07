class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        # # O(n^2)
        # for i in range(len(nums)):
        #     diff = target - nums[i]
        #     for j in range(i + 1, len(nums)):
        #         if nums[j] == diff:
        #             return [i, j]
        # return [-1, -1]

        differences = {} # O(n) space
        for i in range(len(nums)): # O(n) time
            if nums[i] in differences:
                return [differences[nums[i]], i]
            diff = target - nums[i]
            differences[diff] = i
        return [-1, -1]