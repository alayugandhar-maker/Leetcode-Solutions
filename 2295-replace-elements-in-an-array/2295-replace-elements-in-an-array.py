class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        dic={}
        n=len(nums)
        for i in range(n):
            dic[nums[i]]=i
        for i,j in operations:
            curr=dic[i]
            del dic[i]
            dic[j]=curr 
        for key,val in dic.items():
            nums[val]=key
        return nums
        