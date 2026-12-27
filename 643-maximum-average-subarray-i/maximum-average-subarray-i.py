class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:

        n=len(nums)
        l=0
        s=0
        maxi=float("-inf")
        for r in range(n):
            s+=nums[r]
            if r-l+1 > k:
                s-=nums[l]
                l+=1 
            if (r-l+1)==k:
                avg=s/k
                maxi=max(maxi,avg)
        return maxi



            
       

        

        