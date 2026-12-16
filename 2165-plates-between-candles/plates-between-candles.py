import bisect
class Solution:
    def platesBetweenCandles(self, s: str, queries: list[list[int]]) -> list[int]:

        n=len(s)

        

        pref=[0]*(n+1)
        
        plates=[]
        
        for i in range(n):
            if s[i]=="*":
                pref[i+1]=pref[i]+1
            else:
                pref[i+1]=pref[i]
                plates.append(i)
        
        ans=[]
        
        for l,r in queries:
            left=bisect.bisect_left(plates,l)
            right=bisect.bisect_right(plates,r)-1
            if left>=right:
                ans.append(0)
                continue            
            
            ans.append(pref[plates[right]]-pref[plates[left]])
        return ans

        