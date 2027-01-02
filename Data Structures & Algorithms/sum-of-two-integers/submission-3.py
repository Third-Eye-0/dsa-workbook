class Solution:
    def getSum(self, a: int, b: int) -> int:
        mask = 0xFFFFFFFF
        m = 0X7FFFFFFF
        while b!=0:
            c=(a & b) << 1
            a=(a ^ b) & mask
            b=c & mask
        return a if a<= m else ~(a^mask)