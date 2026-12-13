class Solution:
    def findEvenNumbers(self, digits: list[int]) -> list[int]:
        lst=[]
        n=len(digits)
        for i in range(n):
            for j in range(n):
                for k in range(n):

                    if digits[i]==0:
                        continue 
                    if i==j or j==k or k==i:
                        continue
                    if digits[k]%2==0: 
                      ans=digits[i]*100+digits[j]*10+digits[k]
                      lst.append(ans)
        return sorted(set(lst))
