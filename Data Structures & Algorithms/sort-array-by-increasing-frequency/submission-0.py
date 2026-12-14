class Solution:
    def frequencySort(self, nums: List[int]) -> List[int]:
        ans = {}
        for num in nums:
            ans[num] = ans.get(num,0) + 1
        
        nums.sort(key = lambda x: (ans[x],-x))
        return nums 