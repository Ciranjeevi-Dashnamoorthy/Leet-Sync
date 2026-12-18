class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n=len(nums)
        dp=[float("inf")]*(n+1) 
        prefn=[0]*(n+1)
        prefc=[0]*(n+1)
        for i in range(1,n+1):
            prefn[i]=prefn[i-1]+nums[i-1]
            prefc[i]=prefc[i-1]+cost[i-1]
        
        dp[0]=0

        
        for i in range(1,n+1):
            for p in range(i):
                curr=prefn[i] * (prefc[i] - prefc[p]) + k * (prefc[-1] - prefc[p])
                dp[i]=min(dp[i], dp[p] + curr)
                
        return dp[n]



        