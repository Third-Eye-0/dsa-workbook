class Solution:
    def hasDuplicate(self, n: List[int]) -> bool:
        a={}
        for i in n:
            a[i]=a.get(i,0)+1
            if a[i]>1:
                return True
        return False