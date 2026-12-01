class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        
        aub=lcm(a,b)
        auc=lcm(a,c)
        buc=lcm(b,c)
        aubuc=lcm(a,c,b)

        l=1
        r=2*10**9

        def count(num):

            return num//a + num//b + num//c - num//aub - num//auc - num//buc + num//aubuc 
        
        ans=0
        while l<=r:
            mid=l+(r-l)//2
            
            curr=count(mid)
        

            if curr>=n:
                ans=mid
                r=mid-1
            else :
                l=mid+1
            
        return ans
                