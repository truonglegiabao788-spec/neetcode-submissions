class Solution:
    def hammingWeight(self, n: int) -> int:
        count = 0
        for n in bin(n):
            if n == "1":
                count += 1

        return count
