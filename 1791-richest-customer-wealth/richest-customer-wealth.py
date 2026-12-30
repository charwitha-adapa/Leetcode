class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        mx = 0
        for i in (accounts):
            s = sum(i)
            mx = max(mx,s)
        return mx