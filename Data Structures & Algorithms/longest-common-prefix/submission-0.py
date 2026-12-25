class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        min_len = float('inf')
        for char in strs:
            if len(char) < min_len:
                min_len = len(char)
        
        i = 0
        while i < min_len:
            for s in strs:
                if s[i] != strs[0][i]:
                    return strs[0][:i]
            i +=1
        return strs[0][:i]