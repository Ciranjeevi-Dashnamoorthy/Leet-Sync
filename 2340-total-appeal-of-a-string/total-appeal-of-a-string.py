class Solution:
    def appealSum(self, s: str) -> int:

        from collections import defaultdict

        d=defaultdict(list)
        n=len(s)
        for i in range(n):
            if d[s[i]]==[]:
                d[s[i]].append(-1)
            d[s[i]].append(i)
        ans=0
    
        for ch in d:
            d[ch].append(n)
            arr=d[ch]
            m=len(arr)
            for i in range(1,len(arr)-1):
                left=arr[i-1]
                curr=arr[i]
                right=arr[i+1]
                ans+=(curr-left)*(n-curr)
          
        return ans
        