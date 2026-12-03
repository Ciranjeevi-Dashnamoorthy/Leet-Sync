class Solution:
    def isPrintable(self, target: list[list[int]]) -> bool:
        from collections import defaultdict,deque

        m,n=len(target),len(target[0])

        colors={}
        for i in range(m):
            for j in range(n):
                color=target[i][j]
                if color not in colors:
                    colors[color]=[i,i,j,j]
                else:
                    b=colors[color]
                    b[0]=min(b[0],i)
                    b[1]=max(b[1],i)
                    b[2]=min(b[2],j)
                    b[3]=max(b[3],j)
        
        adj=defaultdict(set)
        indegree={}

        for color in colors:
            indegree[color]=0
    
        for color in colors:
            r1,r2,c1,c2=colors[color]
            for i in range(r1,r2+1):
                for j in range(c1,c2+1):
                    curr=target[i][j]
                    if curr!=color and curr not in adj[color]:
                        adj[color].add(curr)
                        indegree[curr]+=1
        
        queue=deque()
        for val in indegree:
            if indegree[val]==0:
                queue.append(val)
        
        op=0
        while queue:
            node=queue.popleft()
            op+=1
            for nei in adj[node]:
                indegree[nei]-=1
                if indegree[nei]==0:
                    queue.append(nei)

        return op==len(colors) 



        