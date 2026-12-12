class Solution:
    def hammingWeight(self, n: int) -> int:
        count = 0
        binary = bin(n)
        for n in str(binary):
            if n == '1':
                count +=1
        
        return count 