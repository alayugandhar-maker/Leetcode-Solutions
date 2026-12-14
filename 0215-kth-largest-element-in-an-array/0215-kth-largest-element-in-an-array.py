class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        n=len(nums)
        nums.sort()
        return nums[n-k]
        