class Solution(object):
    def returnToBoundaryCount(self, nums):
        count=0
        ant=0
        for i in nums:
            ant+=i
            if(ant==0):
                count+=1
        return count
        