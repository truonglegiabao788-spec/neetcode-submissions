class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ans = {}
        for index , number in enumerate(nums):
            dif = target - number
            if dif in ans:
                return [ans[dif], index]
            
            ans[number] = index