class Solution:
    def subarrayGCD(self, nums: list[int], k: int) -> int:
        n=len(nums)
        cnt=0
        for i in range(n):
            gcd=0
            for j in range(i,n):
                gcd=mgcd(gcd,nums[j])
                if gcd==k:
                  cnt+=1
        return cnt
def mgcd(gcd,a):
    return math.gcd(gcd,a)
        