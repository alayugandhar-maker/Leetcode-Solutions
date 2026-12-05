class Solution:
    def distributeCandies(self, candyType: list[int]) -> int:
        n=len(candyType)
        ans=n//2
        dic={}
        for candy in candyType:
            dic[candy]=dic.get(candy,0)+1
        return min(len(dic),ans)
            
        