class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = {}
        for char in strs:
            if ''.join(sorted(char)) in ans:
                ans[''.join(sorted(char))].append(char)
            else:
                ans[''.join(sorted(char))] = [char]
            
        return list(ans.values())