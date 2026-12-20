class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        
        stack=[(float("-inf"),-1)]
        mini=0
        n=len(nums)

        for i in range(n):
            while stack and stack[-1][0]>=nums[i]:
                val,mid=stack.pop()
                left=stack[-1][1]
                mini+=val*(mid-left)*(i-mid)
            stack.append((nums[i],i))
        while len(stack)>1:
            val,mid=stack.pop()
            left=stack[-1][1]
            mini+=val*(mid-left)*(n-mid)
        
        maxi=0
        stack=[(float("inf"),-1)]

        for i in range(n):
            while stack and stack[-1][0]<=nums[i]:
                val,mid=stack.pop()
                left=stack[-1][1]
                maxi+=val*(mid-left)*(i-mid)
            stack.append((nums[i],i))
        
        while len(stack)>1:
            val,mid=stack.pop()
            left=stack[-1][1]
            maxi+=val*(mid-left)*(n-mid)
       
        return maxi-mini

