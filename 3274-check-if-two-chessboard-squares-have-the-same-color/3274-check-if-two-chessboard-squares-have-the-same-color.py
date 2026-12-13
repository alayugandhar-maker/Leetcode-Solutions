class Solution:
    def checkTwoChessboards(self, e1: str, e2: str) -> bool:
        dic={'a':1,'b':2,'c':3,'d':4,'e':5,'f':6,'g':7,'h':8}
        for ch in e1:
            if ch in dic:
                ans1=dic[ch]
            else:
                ans2=int(ch)
        for ch in e2:
            if ch in dic:
                ans3=dic[ch]
            else:
                ans4=int(ch)
        return (ans1+ans2)%2==(ans3+ans4)%2
        
        