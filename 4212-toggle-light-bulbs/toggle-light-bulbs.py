class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:

        bulb=[0]*(101)
        n=len(bulbs)
        
        for num in bulbs:
            bulb[num]+=1
        ans=[]
        for i in range(101):
            if bulb[i]%2==1:
                ans.append(i)
        return sorted(ans)
        