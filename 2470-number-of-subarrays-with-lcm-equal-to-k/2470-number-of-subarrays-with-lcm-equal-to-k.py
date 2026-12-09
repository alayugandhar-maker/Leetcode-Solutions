class Solution:
    def subarrayLCM(self, nums: list[int], k: int) -> int:
        cnt=0
        n=len(nums)
        for i in range(n):
            lcm=1
            for j in range(i,n):
                lcm=math.lcm(lcm,nums[j])
                if lcm==k:
                  cnt+=1
        return cnt        