class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d={}
        delcnt=0
        for ch in s:
            d[ch]=d.get(ch,0)+1
        #d=dict(sorted(d.items(), key=lambda x:x[1]))
        #print(d)
        res=len(d)-k
        
        if res<=0:
            return 0
        for i in sorted(d,key=lambda x:d[x]):
            if len(d)==k:
                break
            delcnt+=d[i]
            del d[i]
        return delcnt

        