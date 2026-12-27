class Solution:
    def maxVowels(self, s: str, k: int) -> int:

        n=len(s)
        l=0
        count=0
        maxi=0
        for r in range(n):
            if s[r] in 'aeiou':
                count+=1
            
            if r-l+1 > k:
                if s[l] in 'aeiou':
                    count-=1 
                l+=1
            
            if r-l+1 == k:
                maxi=max(maxi,count)
        return maxi


        