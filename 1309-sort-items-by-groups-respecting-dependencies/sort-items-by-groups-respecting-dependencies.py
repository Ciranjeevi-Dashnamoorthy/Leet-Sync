class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:

        """
        id the non - group elemnts for easy use 

        two constraints :

        item order matters --> build garph and toposort
        group matters --> build and toposort 

        if cycyle exists in anyone of them --> return []
        else
        based on the ordering of both arrange them 

        """

        from collections import deque

        def topo(adj,indegree):

            queue=deque()
            order=[]
            for i in range(len(indegree)):
                if indegree[i]==0:
                    queue.append(i)
                
            while queue:
                node=queue.popleft()
                order.append(node)
                for nei in adj[node]:
                    indegree[nei]-=1
                    if indegree[nei]==0:
                        queue.append(nei)
            return order if len(order)==len(indegree) else []
            
        for i in range(n):
            if group[i]==-1:
                group[i]=m
                m+=1
        
        itemindegree=[0]*n
        groupindegree=[0]*m
        adj_item=[[] for _ in range(n)]
        adj_group=[[] for _ in range(m)]

        for curr in range(n):
            for prev in beforeItems[curr]:
                adj_item[prev].append(curr)
                itemindegree[curr]+=1

                if group[prev]!=group[curr]:
                    adj_group[group[prev]].append(group[curr])
                    groupindegree[group[curr]]+=1
        
        itemorder=topo(adj_item,itemindegree)
        grouporder=topo(adj_group,groupindegree)

        if not itemorder or not grouporder:
            return []
        
        grp=[[] for _ in range(m)]

        for item in itemorder:
            grp[group[item]].append(item)
        res=[]
        for g in grouporder:
            res.extend(grp[g])
        return res



