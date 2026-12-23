class Solution:
    def maxDistance(self, arr: list[int], m: int) -> int:
        arr=sorted(arr)
        low,high=0,max(arr)-min(arr)
        while low<=high:
            mid=(low+high)//2
            if pos(arr,mid,m):
                low=mid+1
            else:
                high=mid-1
        return high
def pos(arr,mid,m):
    cntball=1
    last=arr[0]
    for i in range(1,len(arr)):
        if arr[i]-last>=mid:
            cntball+=1
            last=arr[i]
    if cntball>=m:
        return True
    else:
        return False
        