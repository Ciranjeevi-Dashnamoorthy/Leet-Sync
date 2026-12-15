class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        rows, cols = len(land), len(land[0])
        ans, top, right = [], {}, {} 
        for r, row in enumerate(land):
            c = 0
            while c < cols:
                if row[c]: 
                    if r == 0 or not land[r - 1][c]:  
                        c2 = c
                        while c2 + 1 < cols and row[c2 + 1]:
                            c2 += 1
                        top[c], right[c] = r, c2
                    if r == rows - 1 or not land[r + 1][c]: 
                        ans.append([top[c], c, r, right[c]])
                    c = right[c]  
                c += 1
        return ans