class Solution:
    def countOdds(self, low: int, high: int) -> int:
        c = 0
        if low%2!=0:
            if high%2==0:
                c = (high-low)//2  + 1
            else:
                c = (high-low)//2  + 1
        else:
            if high%2==0:
                c = (high-low)//2  
            else:
                c = (high-low)//2  + 1
        return c
        