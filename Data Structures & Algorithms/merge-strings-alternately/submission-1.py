class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        #assume both equal
        if len(word1) == len(word2):
            l = r = 0
            char = ''
            while r < len(word1):
                char = char + word1[l] + word2[r]
                l +=1
                r +=1
        elif len(word1) < len(word2):
            l = r = 0
            char = ''
            while l < len(word1):
                char = char +  word1[l] + word2[r]
                l +=1
                r +=1
            char = char + word2[r:]
        else:
            l = r = 0
            char = ''
            while r < len(word2):
                char = char + word1[l] + word2[r]
                l +=1
                r +=1
            char = char + word1[l:]
        
        return char 