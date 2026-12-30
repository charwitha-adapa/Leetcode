class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d = {}
        for i in arr:
            if i in d:
                d[i] += 1
            else:
                d[i] = 1
        l = []
        for i in d:
            if d[i] == 1:
                l.append(i)
        if len(l)>= k:
            return l[k-1]
        else:
            return ("")
        