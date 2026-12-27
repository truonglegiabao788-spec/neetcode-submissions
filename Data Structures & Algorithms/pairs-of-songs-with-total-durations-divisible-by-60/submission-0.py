class Solution:
    def numPairsDivisibleBy60(self, time: List[int]) -> int:
        ans = {}
        count = 0
        for t in time:
            complement = (60 - t % 60) % 60
            if complement in ans:
                count += ans[complement]
            
            ans[t % 60 ] = ans.get(t%60,0) + 1
        return count 