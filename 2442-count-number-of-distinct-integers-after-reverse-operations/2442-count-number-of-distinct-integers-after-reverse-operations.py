class Solution:
    def countDistinctIntegers(self, nums: list[int]) -> int:
        for i in nums[:]:
            temp=i
            rev=0
            while temp>0:
                rem=temp%10
                rev=rev*10+rem
                temp//=10 
            nums.append(rev)
        return len(list(set(nums)))
        
        