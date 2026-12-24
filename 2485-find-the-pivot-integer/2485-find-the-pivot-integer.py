class Solution:
    def pivotInteger(self, n: int) -> int:
        lst=[i for i in range(1,n+1)]
        ans=-1
        for i in range(0,len(lst)):
            sum1=sum(lst[:i+1])
            sum2=sum(lst[i:len(lst)])
            if sum1==sum2:
                ans=lst[i]
        return ans
        