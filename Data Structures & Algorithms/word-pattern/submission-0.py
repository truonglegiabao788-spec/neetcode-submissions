class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        s = s.split()
        if len(s) != len(pattern):
            return False
        
        map_sp = {}
        map_ps = {}
        for c1 , c2 in zip(s,pattern):
            if c1 in map_sp and map_sp[c1] != c2:
                return False
            
            if c2 in map_ps and map_ps[c2] != c1:
                return False
            
            map_sp[c1] = c2
            map_ps[c2] = c1
        
        return True 