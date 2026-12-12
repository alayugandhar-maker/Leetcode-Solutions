class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        first_max=0
        second_max=0
        for num in nums:
            if abs(num)>first_max:
                second_max=first_max
                first_max=abs(num)
            elif abs(num)>second_max:
                second_max=abs(num)
        return first_max*second_max*100000
        