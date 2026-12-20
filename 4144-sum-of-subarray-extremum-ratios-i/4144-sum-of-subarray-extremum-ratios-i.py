class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        add=0
        n=len(nums)
        for i in range(n):
            maxi=float('-inf')
            mini=float('inf')
            for j in range(i,n):
                maxi=max(maxi,nums[j])
                mini=min(mini,nums[j])
                add+=(maxi/mini)
        return add        