class Solution:
    def uniqueMorseRepresentations(self, words: list[str]) -> int:
        d= {'a':".-", 'b':"-...", 'c':"-.-.", 'd':"-..", 'e':".", 'f':"..-.", 'g':"--.", 'h':"....", 'i':"..", 'j':".---", 'k':"-.-", 'l':".-..", 'm':"--", 'n':"-.", 'o':"---", 'p':".--.", 'q':"--.-", 'r':".-.", 's':"...", 't':"-", 'u':"..-", 'v':"...-", 'w':".--", 'x':"-..-", 'y':"-.--", 'z':"--.."}
        lst=[]
        for i in words:
            ans=''
            for j in range(len(i)):
                ans+=d[i[j]]
            lst.append(ans)
        return len(set(lst))
