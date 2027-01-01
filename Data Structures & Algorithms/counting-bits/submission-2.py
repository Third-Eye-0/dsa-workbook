class Solution:
    def countBits(self, n: int) -> List[int]:
        l=[]
        for i in range(n+1):
            r=0
            while(i!=0):
                i=i&(i-1)
                r+=1
            l.append(r)
        return l