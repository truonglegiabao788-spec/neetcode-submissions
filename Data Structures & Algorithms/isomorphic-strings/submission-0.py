class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        ans_s , ans_t = {} , {}
        for c1, c2 in zip(s,t):
            if c1 in ans_s and ans_s[c1] != c2:
                return False
            
            if c2 in ans_t and ans_t[c2] != c1:
                return False
            
            ans_s[c1] = c2
            ans_t[c2] = c1
        
        return True 