class Solution:
    def reverseWords(self, s: str) -> str:
        l = []
        c = ""
        s = s.split()
        for i in s:
            c = i[::-1]
            l.append(c)
        return (' '.join(l))