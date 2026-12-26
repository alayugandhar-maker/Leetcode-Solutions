class Solution:
    def minimumTime(self, time: list[int], totalTrips: int) -> int:
        low,high=1,min(time)*totalTrips
        ans=0
        while low<=high:
            mid=(low+high)//2
            if trip(time,mid,totalTrips):
                ans=mid
                high=mid-1
            else:
                low=mid+1
        return ans 
def trip(time,mid,k):
    cnt=0
    for i in time:
        cnt+=(mid//i)
    return cnt>=k