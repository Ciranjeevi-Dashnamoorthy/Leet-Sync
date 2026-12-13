from collections import defaultdict
class Solution:
    def medianOfUniquenessArray(self, nums: List[int]) -> int:

        n=len(nums)
        t=(n*(n+1))//2
        target=(t+1)//2
        def count(k):
            d=defaultdict(int)
            dis=0
            l=0
            ct=0
            for r in range(n):
                if d[nums[r]]==0:
                    dis+=1
                d[nums[r]]+=1
                while dis>k:
                    d[nums[l]]-=1
                    if d[nums[l]]==0:
                        dis-=1
                    l+=1
                ct+=r-l+1
            return ct
            
    
        l=1
        r=len(set(nums))
        ans=-1
        while l<=r:
            mid=(l+r)//2
            if count(mid)>=target:
                ans=mid
                r=mid-1
            else:
                l=mid+1

        return ans
        