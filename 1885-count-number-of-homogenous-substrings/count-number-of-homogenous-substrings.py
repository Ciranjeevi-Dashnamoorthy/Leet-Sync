class Solution:
    def countHomogenous(self, s: str) -> int:

        i=0
        n=len(s)
        ans=0
        mod=10**9 + 7
        while i<n:
            start=i
            while i+1<n and s[i]==s[i+1]:
                i+=1
            diff=i-start+1 
            ans=(ans+(diff*(diff+1))//2)%mod
            i+=1
        return ans
        