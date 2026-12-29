class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        ans = {}
        ans_sp = Counter(s1)
        l , r = 0 , len(s1)
        for i in range(len(s1)):
            ans[s2[i]] = ans.get(s2[i],0) + 1
        
        if ans_sp == ans:
            return True
            
        while r < len(s2):
            ans[s2[l]] -=1
            if ans[s2[l]] == 0:
                del ans[s2[l]]
            
            ans[s2[r]] = ans.get(s2[r],0) + 1
            if ans == ans_sp:
                return True 
            
            l +=1
            r +=1
        
        return False 