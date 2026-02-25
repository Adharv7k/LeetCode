class Solution(object):
    def convertTemperature(self, celsius):
        ans=[celsius,celsius]
        ans[0]=ans[0]+273.15
        ans[1]=ans[1]*1.80+32.00
        return ans
        