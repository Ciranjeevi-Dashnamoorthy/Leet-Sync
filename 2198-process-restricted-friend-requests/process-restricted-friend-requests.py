class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:

        adj=[[] for _ in range(n)]
        res=defaultdict(set)

        def search(root):
            queue=deque([root])
            vis=set()
            vis.add(root)
            
            while queue:
                node=queue.popleft()
                for nei in adj[node]:
                    if nei not in vis:
                        queue.append(nei)
                        vis.add(nei)
            return vis
                    

        ans=[]
      
        for u,v in requests:
            
            compu=search(u)
            if v in compu:
                ans.append(True)
                continue
            compv=search(v)
            can=True
            for x,y in restrictions:
                if (x in compu and y in compv) or (y in compu and x in compv):
                    can=False
                    break 
            if can:
                adj[u].append(v)
                adj[v].append(u)
            ans.append(can)
        return ans


            

            

        