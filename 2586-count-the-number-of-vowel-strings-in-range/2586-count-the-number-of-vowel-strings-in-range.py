class Solution:
    def vowelStrings(self, words: list[str], left: int, right: int) -> int:
        vowel=['a','e','i','o','u']
        count=0
        for i in range(left,right+1):
            ans=words[i]
            if ans[0] in vowel and ans[-1] in vowel:
                count+=1
        return count

        