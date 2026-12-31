class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        ans  = []
        s = 0
        for i in nums:
            s = s + i
            ans.append(s)
        return ans
        