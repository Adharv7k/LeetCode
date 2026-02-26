class Solution(object):
    def maxDepth(self, s):
        count=0
        max=0
        for i in range(0,len(s)):
            if(s[i]=="("):
                count+=1
                if(count>=max):
                    max=count
            elif(s[i]==")"):
                count-=1
            else:
                pass
        return max


        