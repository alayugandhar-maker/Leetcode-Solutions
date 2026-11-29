class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        low,high=max(weights),sum(weights)
        while low<=high:
            mid=(low+high)//2
            daysreq=daysr(weights,mid)
            
            if daysreq<=days:
                high=mid-1
            else:
                low=mid+1
        return low
def daysr(weights,mid):
    day,load=1,0
    for i in range(len(weights)):
        if load+weights[i]>mid:
            day+=1
            load=weights[i]
        else:
            load+=weights[i]
    return day
        