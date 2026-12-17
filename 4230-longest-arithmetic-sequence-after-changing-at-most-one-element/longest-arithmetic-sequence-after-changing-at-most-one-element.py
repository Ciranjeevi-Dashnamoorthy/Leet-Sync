class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:

        n=len(nums)
        from collections import defaultdict


        d1=defaultdict(int)
        pref=[1]*n
        suff=[1]*n
        pref[1]=2
        suff[-2]=2
        d1[1]=nums[1]-nums[0]
        d2=defaultdict(int)
        d2[n-2]=nums[-1]-nums[-2]
        maxi=2
        for i in range(2,n):
            diff=nums[i]-nums[i-1]
            if d1[i-1]==diff:
                pref[i]=pref[i-1]+1
            else:
                pref[i]=2
        
            d1[i]=diff
            maxi=max(maxi,pref[i-1]+1)

        for i in range(n-3,-1,-1):
            diff=nums[i+1]-nums[i]
            d2[i]=diff
            if diff==d2[i+1]:
                suff[i]=suff[i+1]+1
            else:
                suff[i]=2
            
            maxi=max(maxi,suff[i+1]+1)
        
      
        for i in range(1,n-1):
            diff=nums[i+1]-nums[i-1]
            if diff%2==0:
                half=diff//2
                if i-1==0:
                    if half==d2[i+1]:
                        maxi=max(maxi,suff[i+1]+2)
                    continue
                if i+1==n-1:
                    if half==d1[i-1]:
                        maxi=max(maxi,pref[i-1]+2)
                    continue
                if half==d2[i+1]:
                    maxi=max(maxi,suff[i+1]+2)
                if (half==d1[i-1] and  half==d2[i+1]):
                    maxi=max(maxi,pref[i-1]+suff[i+1]+1)
                if half==d1[i-1]:
                    maxi=max(maxi,pref[i-1]+2)
                
        return maxi
                




        

            

        