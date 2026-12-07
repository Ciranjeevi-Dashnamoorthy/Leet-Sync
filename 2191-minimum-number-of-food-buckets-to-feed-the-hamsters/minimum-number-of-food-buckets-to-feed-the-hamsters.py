class Solution:
    def minimumBuckets(self, nums: str) -> int:

        n=len(nums)
        ans=0
        i=0
        while i<n:

            if nums[i]=="H":
                if i+1<n and nums[i+1]==".":
                    ans+=1
                    i+=3
                elif i-1>=0 and nums[i-1]==".":
                    ans+=1
                    i+=1
                else:
                    return -1
            else:
                i+=1

        return ans
        

        