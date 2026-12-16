class Solution:
    def smallestDistancePair(self, nums: list[int], k: int) -> int:

        """
        BS on answer
        for a fixed mid , count the number of sub s using sw
        """

        nums.sort()
        n=len(nums)
    

        def count(s):
            ct=0
            l=0
            for r in range(n):
                while nums[r]-nums[l]>s:
                    l+=1
                ct+=r-l
            return ct

        l=0
        r=nums[-1]-nums[0]
        ans=-1
        while l<=r:
            mid=(l+r)//2
      
            if count(mid)>=k:
                ans=mid
                r=mid-1
            else:
                l=mid+1
        return ans 
            
        