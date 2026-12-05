class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        a,b=0,math.isqrt(c)
        while a<=b:
            total=a*a+b*b
            if total==c:
                return True
            elif total>c:
                b-=1
            else:
                a+=1
        return False
        
        