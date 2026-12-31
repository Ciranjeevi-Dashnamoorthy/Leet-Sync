class Solution:
    def minStartValue(self, nums: list[int]) -> int:

        n=len(nums)
        curr=0
        mini=float("inf")
        for i in range(n):
            curr+=nums[i]
            mini=min(mini,curr)
        
        if mini>=1:
            return 1
        else:
            return 1-mini
            
        