import heapq
class Solution:
    def minimumEffortPath(self, grid: list[list[int]]) -> int:

        m,n=len(grid),len(grid[0])

        heap=[]
        heapq.heappush(heap,(0,0,0))
        dirs=[(0,1),(1,0),(-1,0),(0,-1)]
        dp=[[float("inf")]*n for _ in range(m)]
        dp[0][0]=0
        while heap:
            cost,r,c=heapq.heappop(heap)
            if cost>dp[r][c]:
                continue

            if r==m-1 and c==n-1:
                return cost
            
            for i,j in dirs:
                nr,nc=i+r,j+c
                if 0<=nr<m and 0<=nc<n :
                    diff=abs(grid[r][c]-grid[nr][nc])
                    maxi=max(cost,diff)
                    if maxi <dp[nr][nc]:
                        dp[nr][nc]=maxi
                        heapq.heappush(heap,(maxi,nr,nc))
            
        
            




        