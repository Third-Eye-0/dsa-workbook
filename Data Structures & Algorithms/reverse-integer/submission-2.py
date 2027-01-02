class Solution:
    def reverse(self, x: int) -> int:
        def rev(n,re):
            if n==0:
                return re
            re=re*10+n%10
            return rev(n//10,re)
        s=-1 if x<0 else 1
        x=abs(x)
        r=rev(x,0)
        r*=s
        min = -2147483648
        max = 2147483647
        if r<min or r>max:
            return 0
        return r