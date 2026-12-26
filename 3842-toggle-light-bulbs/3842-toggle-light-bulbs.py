class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bulbs=sorted(bulbs)
        d={}
        for i in bulbs:
            d[i]=d.get(i,0)+1 
        lst=[]
        for key,value in d.items():
            if d[key]%2==1:
                lst.append(key)
        return lst
        