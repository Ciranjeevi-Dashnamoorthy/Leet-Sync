class Solution:
    def numOfSubarrays(self, nums: list[int], k: int, threshold: int) -> int:

        n=len(nums)
        l=0
        count=0
        s=0
        for r in range(n):
            s+=nums[r]

            if r-l+1 >k:
                s-=nums[l]
                l+=1
            
            if r-l+1 ==k :
                avg=s/k
                if avg>=threshold:
                    count+=1
        return count

        