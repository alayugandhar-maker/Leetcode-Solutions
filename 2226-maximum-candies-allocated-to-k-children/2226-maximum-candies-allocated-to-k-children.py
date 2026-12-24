class Solution:
    def maximumCandies(self, arr: list[int], k: int) -> int:
        low,high=1,max(arr)
        ans=0
        while low<=high:
            mid=(low+high)//2
            if possible(arr,mid,k):
                ans=mid
                low=mid+1
            else:
                high=mid-1
        return ans
def possible(arr,mid,k):
    cnt=0
    for i in range(len(arr)):
        cnt+=(arr[i]//mid)
    if cnt>=k:
        return True
    else:
        return False
        