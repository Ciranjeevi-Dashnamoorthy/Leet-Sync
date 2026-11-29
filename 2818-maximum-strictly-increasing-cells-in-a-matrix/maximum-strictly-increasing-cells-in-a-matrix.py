class Solution:
    def maxIncreasingCells(self, mat: List[List[int]]) -> int:

        
        m,n=len(mat),len(mat[0])

        row=[0]*m
        col=[0]*n

        values=[]  

        for i in range(m):
            for j in range(n):
                values.append((mat[i][j],i,j))
        values.sort()

        i=0
        while i<m*n:
           
            updates=[]
            val,r,c=values[i]
            while i<m*n and val==values[i][0]:
                _,r,c=values[i]
                best=max(row[r]+1,col[c]+1)
                updates.append((r,c,best))
                i+=1

            
            for r,c,best in updates:
                row[r]=max(row[r],best)
                col[c]=max(col[c],best)
        
        return max(max(row),max(col))




