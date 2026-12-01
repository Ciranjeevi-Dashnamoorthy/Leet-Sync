class Solution:
    def longestMountain(self, nums: list[int]) -> int:

        n=len(nums)
        m=max(nums)
        if n<3:
            return 0
        i=0
        j=0
        ans=0
        while j<n-1:
            inc,dec=False,False
            while j<n-1 and nums[j]<nums[j+1]:
                j+=1
                inc=True
            while j<n-1 and nums[j]>nums[j+1]:
                j+=1
                dec=True
                
            print(inc,dec,i,j)
            if inc and dec:
                ans=max(ans,j-i+1)
            while j<n-1 and nums[j]==nums[j+1]:
                j+=1
            i=j

                
                
            
            print(i,j)

        return ans
               

            




        