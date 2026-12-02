class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:

        n=len(s)

        adj=[[] for _ in range(n)]
        
        for u,v in pairs:
            adj[u].append(v)
            adj[v].append(u)

        bucket=defaultdict(list)
        def dfs(node,id):
            vis.add(node)
            bucket[id].append(node)
            for nei in adj[node]:
                if nei not in vis:
                    dfs(nei,id)
            
        vis=set()
        ct=1
        for i in range(n):
            if i not in vis:
                dfs(i,ct)
                ct+=1
                
        new=[""]*n
        for buc in bucket:
            chars=[]
            idx=[]
            for val in bucket[buc]:
                chars.append(s[val])
                idx.append(val)
            chars.sort()
            idx.sort()
            
            for i in range(len(idx)):
                new[idx[i]]=chars[i]
        
        return "".join(new)


        