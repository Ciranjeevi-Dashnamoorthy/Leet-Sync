class Solution:
    def minFlipsMonoIncr(self, s: str) -> int:
        
        ans=float("inf")

        n=len(s)

        one=0
        zero=s.count("0")
        ans=zero
        for i in range(n):
            if s[i]=="1":
                one+=1
            else:
                zero-=1
            ans=min(one+zero,ans)
        return ans