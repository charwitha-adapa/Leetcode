class Solution:
    def secondHighest(self, s: str) -> int:
        s = (set(x for x in s if x in "0123456789"))
        s = list(s)
        if len(s)<2:
            return -1
        else:
            s.sort()
            return(int(s[-2]))