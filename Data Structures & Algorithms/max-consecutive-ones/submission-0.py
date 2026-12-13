class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        if 1 not in nums:
            return 0
        count = 1
        long = count
        for i in range(len(nums)-1):
            if nums[i] == nums[i+1] == 1:
                count +=1
                if count > long:
                    long = count
            else:
                count = 1
        
        return long 