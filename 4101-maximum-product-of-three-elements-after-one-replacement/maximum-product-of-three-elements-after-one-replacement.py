class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        n=len(nums)
        for i in range(n):
            nums[i]=abs(nums[i])
        nums.sort()
        ans=1
        for i in range(n-1,n-3,-1):
            ans*=nums[i]
        ans*=10**5
        return ans
        
        


        