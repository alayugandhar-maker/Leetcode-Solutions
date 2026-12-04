class Solution:
    def unequalTriplets(self, nums: list[int]) -> int:
        cnt=0
       # nums=list(set(nums))
        n=len(nums)
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    if nums[i]!=nums[j] and nums[j]!=nums[k] and nums[i]!=nums[k] and i<j<k:
                        cnt+=1
        return cnt
        