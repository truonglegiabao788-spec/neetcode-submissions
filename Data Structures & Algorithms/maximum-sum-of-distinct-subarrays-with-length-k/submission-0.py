class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        ans = {}
        l , r = 0 , k
        for num in nums[l:r]:
            ans[num] = ans.get(num,0) + 1
        
        #track the leng of ans to == k
        sum_max = 0
        first_window = sum(nums[l:r])
        if len(ans) == k:
            sum_max = first_window
        
        while r < len(nums):
            first_window += nums[r] - nums[l]
            ans[nums[l]] -=1
            if ans[nums[l]] == 0:
                del ans[nums[l]]
            
            ans[nums[r]] = ans.get(nums[r],0) + 1
            if len(ans) == k and first_window > sum_max:
                sum_max = first_window
            
            l +=1
            r +=1
        return sum_max