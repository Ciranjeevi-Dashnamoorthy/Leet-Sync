class Solution:
    def crackSafe(self, n: int, k: int) -> str:

        start="0"*(n-1)
        vis=set()

        stack=[(start,"")]
        ans=[]

        while stack:
            u,digit=stack[-1]
            fl=True
            for i in range(k):
                ch=chr(ord("0")+i)
                edge=u+ch

                if edge not in vis:
                    vis.add(edge)
                    v=edge[1:]
                    stack.append((v,ch))
                    fl=False
                    break
           
            if fl:
                stack.pop()
                if digit!="":
                    ans.append(digit)

        ans.append(start)
        return "".join(ans)
        