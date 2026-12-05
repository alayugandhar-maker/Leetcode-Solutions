class Solution:
    def countTriples(self, n: int) -> int:
        cnt=0
        a=1
        while a<=n:
            b=1
            while b<=n:
                c=int((a**2+b**2)**0.5)
                if c<=n and c*c==a*a+b*b:
                    cnt+=1
                b+=1
            a+=1
        return cnt