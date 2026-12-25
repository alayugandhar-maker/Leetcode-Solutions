class Solution:
    def minSpeedOnTime(self, dist: list[int], hour: float) -> int:
        low,high=1,10**7
        ans=-1
        while low<=high:
            mid=(low+high)//2
            if ti(dist,mid,hour):
                ans=mid
                high=mid-1
            else:
                low=mid+1
        return ans 
def ti(dist,mid,hour):
    import math
    tc=0
    for i in range(len(dist)-1):
        tc+=math.ceil(dist[i]/mid)
    tc+=dist[-1]/mid
    return tc<=hour

        