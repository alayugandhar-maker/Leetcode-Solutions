class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        dic={}
        lst=[]
        for val in nums:
            dic[val]=dic.get(val,0)+1
        for key,val in dic.items():
            if val==2:
                lst.append(key)
        return lst
        