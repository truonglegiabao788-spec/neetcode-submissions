class Solution:
    def frequencySort(self, s: str) -> str:
        ans = {}
        for word in s:
            ans[word] = ans.get(word,0) + 1
        
        s = list(s)
        s.sort(key = lambda x: (-ans[x],x))
        return ''.join(s)