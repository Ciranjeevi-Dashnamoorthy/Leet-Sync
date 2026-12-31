class Solution:
    def subarraysWithKDistinct(self, nums: List[int], k: int) -> int:
        

        n=len(nums)
        
        def win(k):
            l=0
            curr=0
            ans=0
            d=defaultdict(int)
            dis=0
            for r in range(n):
                d[nums[r]]+=1
                if d[nums[r]]==1:
                    dis+=1
                while dis>k:
                    d[nums[l]]-=1
                    if d[nums[l]]==0:
                        dis-=1
                    l+=1
                ans+=(r-l+1)
            return ans 

        atmostk=win(k)
        atmostk1=win(k-1)

        return atmostk-atmostk1
    
                    

                

            
        
        