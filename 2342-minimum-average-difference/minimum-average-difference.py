class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:

        n=len(nums)
        s=sum(nums)
        ans=float("inf")
        curr=0
        idx=-1
        for i in range(n):
            s-=nums[i]
            curr+=nums[i]

            left=curr//(i+1)
            right=0
            if (n-i-1)>0:
                right=s//(n-i-1)
            
            if ans>abs(left-right):
                ans=abs(left-right)
                idx=i
        return idx
        