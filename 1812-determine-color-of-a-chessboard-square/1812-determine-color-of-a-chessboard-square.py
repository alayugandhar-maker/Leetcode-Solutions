class Solution:
    def squareIsWhite(self, coordinates: str) -> bool:
        dic={'a':1,'b':2,'c':3,'d':4,'e':5,'f':6,'g':7,'h':8}
        for char in coordinates:
            if char in dic:
                ans=dic[char]
            else:
                ans1=int(char)
        if (ans+ans1)%2==0:
            return False
        else:
            return True

        