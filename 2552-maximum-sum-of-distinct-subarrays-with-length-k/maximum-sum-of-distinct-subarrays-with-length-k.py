from collections import defaultdict
class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) :

        d=defaultdict(int)
        s=0
        n=len(nums)
        l=0
        maxi=0

        for r in range(n):
            s+=nums[r]
            d[nums[r]]+=1
         
            while d[nums[r]]>1:
                d[nums[l]]-=1
                s-=nums[l]
                l+=1
            
            if r-l+1 >k:
                d[nums[l]]-=1
                s-=nums[l]
                l+=1 
          
            if r-l+1 ==k :
                maxi=max(maxi,s)
        return maxi
            

            
        






        
        