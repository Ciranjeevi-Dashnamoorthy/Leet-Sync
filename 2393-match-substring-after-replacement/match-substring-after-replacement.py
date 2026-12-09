class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:

        l=0
        n=len(s)
        m=len(sub)
        d=defaultdict(set)
        for o,ne in mappings:
            d[o].add(ne)
        for r in range(n):
            
            if r-l+1>m:
                l+=1
            if r-l+1==m:
                subs=s[l:r+1]
                fl=True
                
                for i in range(m):
                    if subs[i]!=sub[i] and subs[i] not in d[sub[i]]:
                   
                        fl=False
                        break
                if fl:
                    return True
        return False
                

            
        