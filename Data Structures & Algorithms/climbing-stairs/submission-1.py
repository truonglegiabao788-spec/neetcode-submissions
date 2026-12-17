class Solution:
    def climbStairs(self, n: int, acc1=1, acc0=1) -> int:

        if n == 0:
            return acc1
        if n == 1:
            return acc0
        else:
            return self.climbStairs(n - 1, acc0, acc1 + acc0)
