class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        c=[0]*(max(nums)+1)
        for i in range(len(nums)):
            c[nums[i]]+=1
        j=0
        for i in range(len(c)):
            while c[i]!=0:
                nums[j]=i
                c[i]-=1
                j+=1

                