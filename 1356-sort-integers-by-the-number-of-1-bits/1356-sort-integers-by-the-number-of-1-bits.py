class Solution:
    def sortByBits(self, arr: list[int]) -> list[int]:
        d={}
        lst=[]
        for i in arr:
            a=i.bit_count()
            d[i]=a 
        print(d)
        for val in d.values():
            lst.append(val)
        arr.sort(key=lambda x: (d[x], x))
        return arr
        

        