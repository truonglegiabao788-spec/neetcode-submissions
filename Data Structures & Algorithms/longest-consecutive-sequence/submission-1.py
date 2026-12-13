class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        count = 1
        long = 1
        if not nums:
            return 0
        nums = sorted(list(set(nums)))
        for u in range(len(nums)-1):
            if nums[u+1] > nums[u] and nums[u+1] - nums[u] == 1:
                count +=1
                if count > long:
                    long = count
            else:
                count = 1
        return long 