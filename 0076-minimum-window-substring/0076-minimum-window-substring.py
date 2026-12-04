class Solution:
    def minWindow(self, s: str, t: str) -> str:
        l,r=0,0
        cnt=0
        sindex=-1
        minlen=float('inf')
        m,n=len(t),len(s)
        lst=[0]*256
        for i in range(m):
            lst[ord(t[i])]+=1
        while r<n:
            if lst[ord(s[r])]>0:
                cnt+=1
            lst[ord(s[r])]-=1
            while cnt==m:
                if r-l+1<minlen:
                    minlen=r-l+1
                    sindex=l 
                lst[ord(s[l])]+=1
                if lst[ord(s[l])]>0:
                    cnt-=1
                l+=1
            r+=1
        if sindex==-1:
            return ""
        else:
            return s[sindex:sindex+minlen]

        