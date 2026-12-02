class Solution:
    def kthPalindrome(self, queries: list[int], n: int) -> list:

        m=len(queries)
        res=[]
        half=(n+1)//2
        start=10**(half-1)
        end=10**half -1

        for num in queries:
            curr=start+num-1
            if curr>end:
                res.append(-1)
            else:
                curr=str(curr)
                if n%2==0:
                    res.append(int(curr+curr[::-1]))
                else:
                    res.append(int(curr+curr[:-1][::-1]))
        return res


                



        