class Solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        n=len(arr)
        low,high=0,n-1
        while low<=high:
            mid=(low+high)//2
            if arr[mid-1]<arr[mid]>arr[mid+1]:
                return mid
            elif arr[mid-1]<arr[mid]:
                low=mid+1
            elif arr[mid]>arr[mid+1]:
                high=mid-1
            else:
                low=mid+1
        