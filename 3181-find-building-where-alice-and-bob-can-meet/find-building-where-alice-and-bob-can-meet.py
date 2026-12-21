from collections import defaultdict

class Solution:
    def leftmostBuildingQueries(self, nums: List[int], queries: List[List[int]]) -> List[int]:

        n=len(nums)
        d=defaultdict(list)
        res=[-1]*len(queries)
        idx=0
        for l,r in queries:
            if l>r:
                l,r=r,l
            
            if l==r:
                res[idx]=l
            elif nums[l]<nums[r]:
                res[idx]=r
            else:
                d[r].append((nums[l],idx))
            idx+=1
        
        stack=[]

        for i in range(n-1,-1,-1):
            
            for target,idx in d[i]:

                l=0
                r=len(stack)-1
                ans=-1

                while l<=r:
                    mid=(l+r)//2
                    if nums[stack[mid]]>target:
                        ans=stack[mid]
                        l=mid+1
                    else:
                        r=mid-1
                res[idx]=ans
            
            while stack and nums[stack[-1]]<=nums[i]:
                stack.pop()
            stack.append(i)

        return res



        