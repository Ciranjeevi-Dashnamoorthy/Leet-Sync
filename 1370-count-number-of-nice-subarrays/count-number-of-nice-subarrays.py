class Solution:
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:

        n=len(nums)

        def win(k):
            l=0
            curr=0
            ans=0
            for r in range(n):
                if nums[r]%2==1:
                    curr+=1
                while curr>k:
                    if nums[l]%2==1:
                        curr-=1
                    l+=1
                ans+=(r-l+1)
            return ans 

        atmostk=win(k)
        atmostk1=win(k-1)

        return atmostk-atmostk1
    

        