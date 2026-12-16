class Solution:
    def longestSubarray(self, nums: List[int]) -> int:

        n=len(nums)
        pre=[1]*n
        suff=[1]*n
        maxi=1
        for i in range(1,n):
            if nums[i-1]<=nums[i]:
                pre[i]=pre[i-1]+1
         
            maxi=max(maxi,pre[i-1]+1)
        for i in range(n-2,-1,-1):
            if nums[i]<=nums[i+1]:
                suff[i]=suff[i+1]+1
            maxi=max(maxi,suff[i+1]+1)
        
        for i in range(1,n-1):
            if nums[i-1]<=nums[i+1]:
                maxi=max(maxi,1+pre[i-1]+suff[i+1])
        return maxi
        

                    
                
        