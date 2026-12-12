class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        n=len(nums)
        for i in range(n):
            nums[i]=abs(nums[i])
        nums.sort()
        ans=nums[-1]*nums[-2]
        ans*=10**5
        return ans
        
        


        