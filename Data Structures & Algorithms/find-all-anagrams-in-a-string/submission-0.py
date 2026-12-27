class Solution(object):
    def findAnagrams(self, s, p):
        l , r = 0 , len(p)
        #use dictionary here?
        ans_p = {} # stays fixed 
        ans = []
        for char in p:
            ans_p[char] = ans_p.get(char,0) + 1
        res = {}
        for letter in s[l:r]:
            res[letter] = res.get(letter,0) + 1
        if res == ans_p:
            ans.append(l)
        # l = 0 
        # r = 3
        while r < len(s):
            res[s[l]] -=1
            if res[s[l]] == 0:
                del res[s[l]]
            
            res[s[r]] = res.get(s[r],0) + 1

            if res == ans_p:
                ans.append(l+1)
            
            l +=1
            r +=1

        return ans