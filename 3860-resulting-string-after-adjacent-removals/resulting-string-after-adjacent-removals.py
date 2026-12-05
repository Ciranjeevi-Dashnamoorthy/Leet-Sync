class Solution:
    def resultingString(self, s: str) -> str:

        st=ord("a")
        se=set()
        n=len(s)
        se.add("za")
        for i in range(25):
            curr=chr(st+i)
            next=chr(st+i+1)
            se.add(curr+next)
            se.add(next+curr)
        stack=[]

        for i in range(n):
            if stack and (stack[-1]+s[i] in se or s[i]+stack[-1] in se):
                stack.pop()
            else:
                stack.append(s[i])
        return "".join(stack)