class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        n=len(matrix)
        m=len(matrix[0])
        for i in range(n):
            if bs(matrix[i],target):
                return True
        return False
def bs(arr,t):
    low,high=0,len(arr)-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==t:
            return True
        elif arr[mid]>t:
            high=mid-1
        else:
            low=mid+1

        
        