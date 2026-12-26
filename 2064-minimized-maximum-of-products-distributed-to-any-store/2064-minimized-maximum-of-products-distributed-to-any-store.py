class Solution:
    def minimizedMaximum(self, n: int, quantities: list[int]) -> int:
        low,high=1,max(quantities)
        ans=0
        while low<=high:
            mid=(low+high)//2
            if possible(quantities,mid,n):
                ans=mid
                high=mid-1
            else:
                low=mid+1
        return ans

def possible(quantities,mid,n):
    cnt=0
    for i in quantities:
        cnt+=((i+mid-1)//mid)
    return cnt<=n
   
        