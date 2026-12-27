from collections import defaultdict
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        d=defaultdict(int)

        n=len(s)

        l=0
        maxi=0
        for r in range(n):
            d[s[r]]+=1

            while d[s[r]]>1:
                d[s[l]]-=1
                l+=1
            
            
            maxi=max(maxi,r-l+1)
        return maxi
        

        
        
                
