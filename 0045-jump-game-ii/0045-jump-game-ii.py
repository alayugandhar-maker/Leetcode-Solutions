class Solution:
    def jump(self, nums: list[int]) -> int:
        left,right=0,0
        jumps=0
        n=len(nums)
        while right<n-1:
            farthest=0
            for i in range(left,right+1):
                farthest=max(i+nums[i],farthest)
            left=right+1
            right=farthest
            jumps+=1
        return jumps

        