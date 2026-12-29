class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        min_length = float('inf')
        l = r = 0
        running_sum = 0 
        while r < len(nums):
            running_sum += nums[r]
            while running_sum >= target:
                if min_length > r - l + 1:
                    min_length = r - l + 1
                
                running_sum -= nums[l]
                l +=1
            r +=1
        
        if min_length == float('inf'):
            return 0
        return min_length