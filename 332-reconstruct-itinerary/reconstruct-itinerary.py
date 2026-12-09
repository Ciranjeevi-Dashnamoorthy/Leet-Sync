class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:

        from collections import defaultdict

        adj=defaultdict(list)
        deg=defaultdict(int)
        

        for u,v in tickets:
            adj[u].append(v)
            deg[u]+=1
            deg[v]-=1
            
        for v in adj:
            adj[v].sort(reverse=True)
        
        start="JFK"
        stack=[start]
        path=[]

        while stack:
            u=stack[-1]
            if adj[u]:
                stack.append(adj[u].pop())
            else:
                path.append(stack.pop())
        
        return path[::-1]
        

        