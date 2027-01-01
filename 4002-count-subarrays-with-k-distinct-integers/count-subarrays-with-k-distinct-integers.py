class Solution:
    def countSubarrays(self, nums: list[int], k: int, m: int) -> int:

        n=len(nums)
        
        def win(k1):
            l=0
            curr=0
            ans=0
            d=defaultdict(int)
            dis=0
            atleast=0
            for r in range(n):
                d[nums[r]]+=1
                if d[nums[r]]==m:
                    atleast+=1
                if d[nums[r]]==1:
                    dis+=1
                while dis>=k1 and atleast>=k:
                    d[nums[l]]-=1
                    if d[nums[l]]==0:
                        dis-=1
                    if d[nums[l]]==m-1:
                        atleast-=1

                    l+=1
                ans+=l
            return ans 

        atmostk=win(k)
        atmostk1=win(k+1)

        return atmostk-atmostk1
        