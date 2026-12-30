class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        
        
        d=Counter(arr)
        ct=0
        for ch in arr:
            if d[ch]==1:
                ct+=1
            if ct==k:
                return ch 
        return ""
        