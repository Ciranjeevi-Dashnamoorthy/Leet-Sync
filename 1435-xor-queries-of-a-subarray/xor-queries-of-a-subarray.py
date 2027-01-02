class Solution:
    def xorQueries(self, arr: list[int], queries: list[list[int]]) -> list[int]:

        n=len(arr)

        pref=[0]*(n+1)

        for i in range(1,n+1):
            pref[i]=pref[i-1]^arr[i-1]

        ans=[]
        for l,r  in queries:
            curr=pref[r+1]^pref[l]
            ans.append(curr)
        return ans 
