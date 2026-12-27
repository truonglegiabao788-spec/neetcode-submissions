class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        res = []
        l = r = 0
        while l < len(s) and r < len(t):
            if s[l] == t[r]:
                res.append(s[l])
                l +=1
                r +=1
            else:
                r +=1
        
        return res == list(s)


