class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        low,high=max(nums),sum(nums)
        ans=0
        while low<=high:
            mid=(low+high)//2
            if predict(nums,mid,k):
                ans=mid
                high=mid-1
            else:
                low=mid+1
        return  ans
def predict(nums,mid,k):
    count=1
    ans1=0
    for i in nums:
        if i>mid:
            return False
        if ans1+i<=mid:
            ans1+=i
        else:
            count+=1
            ans1=i
    if count>k:
        return False
    return True
        