class Solution:
    def addBinary(self, a: str, b: str) -> str:
        i=len(a)-1
        j=len(b)-1
        res=[]
        c=0
        while i>=0 or j>=0 or c>0:
            a1=int(a[i]) if i>=0 else 0
            b1=int(b[j]) if j>=0 else 0
            t=a1+b1+c
            res.append(t%2)
            c=t//2
            i-=1;j-=1
        res.reverse()
        return ''.join(map(str,res))