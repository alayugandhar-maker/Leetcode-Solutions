class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n=len(nums)
        add=0
        for i in range(n):
            maxi=float('-inf')
            mini=float('inf')
            for j in range(i,n):
                maxi=max(maxi,nums[j])
                mini=min(mini,nums[j])

                add+=(maxi-mini)
        return add
        