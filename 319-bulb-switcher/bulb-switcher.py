class Solution:
    def bulbSwitch(self, n: int) -> int:
        
        """
        brute way is to find the sivisores of 1 to n

        if i th divisor count is --> odd - bulb off
                                     even - bulb on 

        divisor always comes in pairs ****

        (d,i/d) --> i= d**2 

        perfect squares are answer

        """
        k=1
        ct=0
        while k*k<=n:
            ct+=1
            k+=1
        return ct
        


        