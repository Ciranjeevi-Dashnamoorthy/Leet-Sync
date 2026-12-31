class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:

        n=len(nums)

        pref=[0]*(n+1)

        for i in range(1,n+1):
            pref[i]=pref[i-1]+nums[i-1]
        
        res=[]

        for i in range(n):
            left=pref[i]
            right=pref[-1]-pref[i+1]
            res.append(abs(left-right))
        
        return res

        

        