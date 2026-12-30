class Solution:
    def reverseWords(self, s: str) -> str:
        s = s.split()
        l = [x[::-1] for x in s]
        return (' '.join(l))