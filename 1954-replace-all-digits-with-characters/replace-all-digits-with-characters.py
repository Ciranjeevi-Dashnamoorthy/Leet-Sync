class Solution:
    def replaceDigits(self, s: str) -> str:
        n=len(s)
        ans=""
        for i in range(0,n,2):
            if i==n-1:
                ans+=s[i]
                continue
            num=int(s[i+1])
            ch=s[i]
            ans+=ch
            ans+=chr(ord(ch)+num)
        return ans


        