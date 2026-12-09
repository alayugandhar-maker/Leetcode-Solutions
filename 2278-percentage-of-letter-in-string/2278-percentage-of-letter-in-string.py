class Solution:
    def percentageLetter(self, s: str, letter: str) -> int:
        cnt=0
        for ch in s:
            if ch==letter:
                cnt+=1
        return floor((cnt/len(s))*100)
        