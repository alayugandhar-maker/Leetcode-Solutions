class Solution:
    def maximumDifference(self, nums: list[int]) -> int:
        maxdiff=float('-inf')
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i]<nums[j]:
                    maxdiff=max(maxdiff,nums[j]-nums[i])
        if maxdiff!=float('-inf'):
            return maxdiff
        else:
            return -1
        