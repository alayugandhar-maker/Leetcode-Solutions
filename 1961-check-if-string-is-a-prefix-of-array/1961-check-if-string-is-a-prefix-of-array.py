class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        s1=''
        for word in words:
            s1+=word 
            if s1==s:
                return True 
        return False

       