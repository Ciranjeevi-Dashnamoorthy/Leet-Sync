from collections import deque
class Solution:
    def minCost(self, grid: list[list[int]]) -> int:

        m,n=len(grid),len(grid[0])

        queue=deque()
        dp=[[float("inf")]*n for _ in range(m)]
        dp[0][0]=0
      
        queue.append((0,0))
        dirs={
            1:(0,1),
            2:(0,-1),
            3:(1,0),
            4:(-1,0)
        }
        while queue:
            r,c,=queue.popleft()
            d=dp[r][c]


        
            if r==m-1 and c==n-1:
                return d 
            for arrow in dirs:
                i,j=dirs[arrow]
                nr=r+i
                nc=j+c
                
                if 0<=nr<m and 0<=nc<n :
                    cost=d
                    w=0
                    if arrow!=grid[r][c]:
                        w=1
                    
                    if cost+w<dp[nr][nc]:
                        dp[nr][nc]=cost+w 
                        if w==0:
                            queue.appendleft((nr,nc))
                        else:
                            queue.append((nr,nc))
        
                

                       