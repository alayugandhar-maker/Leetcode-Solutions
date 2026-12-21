class Solution:
    def divideArray(self, nums: list[int]) -> bool:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        isTrue=True 
        for key,val in d.items():
            if d[key]%2!=0:
                isTrue=False
                break 
        return isTrue
        