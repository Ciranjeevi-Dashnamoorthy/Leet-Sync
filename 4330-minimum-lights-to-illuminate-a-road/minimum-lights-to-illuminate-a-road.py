class Solution:
    def minLights(self, lights: list[int]) -> int:
            n=len(lights)
            res=[0]*(n+1)
            
            for i in range(n):
               if lights[i]>0:
                st=max(0,i-lights[i])
                end=min(n-1,i+lights[i])
                res[st]+=1
                res[end+1]-=1
           

            cov=[0]*n
            curr=0
            for i in range(n):
                curr+=res[i]
                cov[i]=curr
            ct=0
            
            for i in range(n):
                if cov[i]==0:
                    ct+=1
                    if i+1>n:
                        cov[i+1]=1
            
            i=0
            ct=0
            while i<n:
                if cov[i]>0:
                    i+=1
                    continue
                ct+=1
                pos=min(i+1,n-1)

                l=max(0,pos-1)
                r=min(n-1,pos+1)

                for k in range(l,r+1):
                    cov[k]=1
                i=r+1
            return ct
            
            

        