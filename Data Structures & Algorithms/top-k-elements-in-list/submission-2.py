class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ans = {}
        for num in nums:
            ans[num] = ans.get(num,0) + 1
        
        nums = sorted(ans, key = lambda x: -ans[x])
        return nums[:k]