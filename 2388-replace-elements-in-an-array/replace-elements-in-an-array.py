class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:

        from collections import defaultdict

        d=defaultdict(int)
        n=len(nums)

        for i in range(n):
            d[nums[i]]=i
        
        for o,n in operations:
            idx=d[o]
            nums[idx]=n
            d[n]=idx
            
        return nums
        